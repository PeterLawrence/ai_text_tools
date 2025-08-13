# main.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import language_tool_python
import requests
import json

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Initialize LanguageTool
tool = language_tool_python.LanguageTool('en-GB')

# Ollama Configuration
OLLAMA_API_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2:latest"

class TextRequest(BaseModel):
    text: str

async def get_ollama_suggestion(text: str):
    prompt = f"Given the following text, provide suggestions for grammar, spelling, rephrasing, and overall improvement. Use Britush English and be concise and focus on actionable advice. Text: \"{text}\""
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=90) # Increased timeout for potentially longer AI responses
        response.raise_for_status()
        data = response.json()
        if 'response' in data:
            raw_response = data['response'].strip()
            # Split by common list delimiters if the model returns a list
            suggestions = [s.strip() for s in raw_response.split('\n') if s.strip()]
            # Refine suggestions to remove conversational filler or leading numbers
            cleaned_suggestions = []
            for s in suggestions:
                # Remove leading numbers/bullet points like "1. ", "- "
                if s and (s[0].isdigit() and s[1:].startswith(". ") or s.startswith("- ")):
                    cleaned_suggestions.append(s[s.find(' ')+1:].strip())
                else:
                    cleaned_suggestions.append(s)
            return cleaned_suggestions
        return ["No specific suggestions from AI."]
    except requests.exceptions.RequestException as e:
        print(f"Error communicating with Ollama: {e}")
        return [f"Error fetching AI suggestions: {e}"]
    except json.JSONDecodeError:
        print("Invalid JSON response from Ollama.")
        return ["Error: Invalid JSON response from AI."]

async def get_ollama_paraphrases(text: str):
    # Prompt Ollama for multiple paraphrases
    prompt = f"Rephrase the following text in at least three different ways using British Englist. Each rephrased version should be on a new line. Text: \"{text}\""
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=90) # Increased timeout
        response.raise_for_status()
        data = response.json()
        if 'response' in data:
            raw_response = data['response'].strip()
            # Split the response into multiple lines to get different paraphrases
            paraphrases = [p.strip() for p in raw_response.split('\n') if p.strip()]
            
            # Filter out any exact duplicates or the original text if it reappears
            unique_paraphrases = []
            for p in paraphrases:
                # Remove common leading list markers like "1. ", "- ", etc.
                if p and (p[0].isdigit() and p[1:].startswith(". ") or p.startswith("- ")):
                    p = p[p.find(' ')+1:].strip()
                if p.lower() != text.lower() and p not in unique_paraphrases:
                    unique_paraphrases.append(p)
            
            return unique_paraphrases if unique_paraphrases else ["Could not generate distinct paraphrases."]
        return ["No paraphrases generated."]
    except requests.exceptions.RequestException as e:
        print(f"Error communicating with Ollama: {e}")
        return [f"Error fetching paraphrases: {e}"]
    except json.JSONDecodeError:
        print("Invalid JSON response from Ollama.")
        return ["Error: Invalid JSON response from AI."]


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# New endpoint to serve the paraphrasing tool page
@app.get("/paraphrase_tool", response_class=HTMLResponse)
async def serve_paraphrase_tool(request: Request):
    return templates.TemplateResponse("paraphrase.html", {"request": request})

# New API endpoint for paraphrasing
@app.post("/paraphrase")
async def paraphrase_text(text_request: TextRequest):
    input_text = text_request.text
    paraphrases = await get_ollama_paraphrases(input_text)
    return {
        "original_text": input_text,
        "paraphrased_texts": paraphrases
    }


@app.post("/check_text")
async def check_text(text_request: TextRequest):
    input_text = text_request.text
    matches = tool.check(input_text)

    # Prepare for highlighting AND correction
    highlighted_text_parts = []
    corrected_text_parts = []
    last_end = 0
    errors_detected = []

    # Sort matches by offset to ensure correct processing
    matches.sort(key=lambda m: m.offset)

    for match in matches:
        start, end = match.offset, match.offset + match.errorLength
        error_text = input_text[start:end]
        
        replacement_text = match.replacements[0] if match.replacements else error_text

        highlighted_text_parts.append(input_text[last_end:start])
        corrected_text_parts.append(input_text[last_end:start])

        error_type = "grammar"
        color = "green"
        
        is_spelling_error = False
        
        if match.ruleId:
            rule_id_upper = match.ruleId.upper()
            if any(kw in rule_id_upper for kw in ["SPELLING", "MORFOLOGIK", "TYPOGRAPHICAL", "ORTHOGRAPHY"]):
                is_spelling_error = True
        
        if match.category:
            category_name_upper = match.category.upper()
            if "SPELLING" in category_name_upper or "ORTHOGRAPHY" in category_name_upper:
                is_spelling_error = True

        if hasattr(match, 'ruleIssueType') and match.ruleIssueType:
             if match.ruleIssueType == 'misspelling':
                 is_spelling_error = True

        if is_spelling_error:
            error_type = "spelling"
            color = "aqua"

        errors_detected.append({
            "message": match.message,
            "error_text": error_text,
            "suggested_replacements": match.replacements,
            "offset": match.offset,
            "length": match.errorLength,
            "ruleId": match.ruleId,
            "context": match.context,
            "type": error_type
        })

        highlighted_text_parts.append(f'<span style="background-color:{color};">{replacement_text}</span>')
        corrected_text_parts.append(replacement_text)
        
        last_end = end

    highlighted_text_parts.append(input_text[last_end:])
    corrected_text_parts.append(input_text[last_end:])

    highlighted_html = "".join(highlighted_text_parts)

    ai_suggestions = await get_ollama_suggestion(input_text)

    return {
        "original_text": input_text,
        "highlighted_text_html": highlighted_html,
        "errors_detected": errors_detected,
        "ai_suggestions": ai_suggestions
    }
