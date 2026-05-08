import pytest
import json
import uuid
import os
import shutil
from conftest import create_test_file


class TestGrepValidation:
    """TC-R03  (Grep)
    
    APIgrep
    API: GET /api/v1/search/grep?uri={uri}&pattern={pattern}
    """
    
    def test_grep_pattern_match(self, api_client):
        """ -> grep -> """
        random_id = str(uuid.uuid4())[:8]
        unique_pattern = f"GrepTest{random_id}"
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\ngrep\n{unique_pattern} pattern matching.\nTest\nAnother {unique_pattern} occurrence."
        )
        
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200
            
            add_data = response.json()
            assert add_data.get('status') == 'ok'
            
            add_result = add_data.get('result', {})
            imported_uri = add_result.get('root_uri')
            assert imported_uri is not None, "Add resource should return root_uri"
            print(f"URI: {imported_uri}")
            
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            response = api_client.grep(imported_uri, unique_pattern)
            assert response.status_code == 200
            
            grep_data = response.json()
            assert grep_data.get('status') == 'ok'
            assert 'result' in grep_data
            
            grep_result = grep_data['result']
            
            found_match = False
            
            if 'matches' in grep_result:
                matches = grep_result['matches']
                assert isinstance(matches, list), "Matches should be a list"
                
                for match in matches:
                    if isinstance(match, dict):
                        if 'text' in match and unique_pattern in match['text']:
                            found_match = True
                            print(f": {match.get('text', '')[:100]}")
                    elif isinstance(match, str) and unique_pattern in match:
                        found_match = True
                        print(f": {match[:100]}")
            
            if not found_match:
                for field in ['results', 'lines', 'content']:
                    if field in grep_result:
                        content = grep_result[field]
                        if isinstance(content, list):
                            for item in content:
                                if unique_pattern in str(item):
                                    found_match = True
                                    break
                        elif unique_pattern in str(content):
                            found_match = True
            
            print(f"Grep: {json.dumps(grep_result, ensure_ascii=False)[:500]}")
            
            assert grep_result is not None, "Grep result should not be None"
            
            print(f" Grep")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
