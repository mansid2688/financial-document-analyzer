from services.parser import extract_text_from_pdf
from services.analyzer import analyze_text_to_json
from services.storage import save_result
import json, os

def process_file(file_path, user_id, filename):
    try:
        text = extract_text_from_pdf(file_path)
        result = analyze_text_to_json(text)
        saved = save_result(user_id, filename, result)
        result['_saved_id'] = saved
        # Optionally write outputs
        out = os.path.join('outputs', f'{saved}.json')
        with open(out, 'w') as f:
            json.dump(result, f, indent=2)
        return {'status':'ok','id':saved}
    except Exception as e:
        return {'status':'error','error': str(e)}
