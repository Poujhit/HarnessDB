import pytest
import json
import uuid
import os
import shutil
from conftest import create_test_file


class TestIntentExtendedSearch:
    """TC-R06  (Search)
    
    API
    - search() 
    -  session_id 
    -  find() search 
    """
    
    def test_intent_extended_search(self, api_client):
        """create_session -> add_message -> search(with session_id)"""
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"intent_search_{random_id}"
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\n\n{unique_keyword}test\nOAuth"
        )
        
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200
            
            add_data = response.json()
            assert add_data.get('status') == 'ok'
            print(f"")
            
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            response = api_client.create_session()
            assert response.status_code == 200
            create_data = response.json()
            assert create_data.get('status') == 'ok'
            
            session_id = create_data['result']['session_id']
            assert session_id is not None
            print(f": {session_id}")
            
            response = api_client.add_message(session_id, "user", 
                f"OAuth{random_id}")
            assert response.status_code == 200
            msg_data = response.json()
            assert msg_data.get('status') == 'ok'
            print(f"")
            
            search_query = ""
            response = api_client.search(search_query)
            assert response.status_code == 200
            
            search_data = response.json()
            assert search_data.get('status') == 'ok'
            assert 'result' in search_data
            
            search_result = search_data['result']
            
            assert 'memories' in search_result or 'resources' in search_result or 'results' in search_result
            
            total_results = 0
            for field in ['memories', 'resources', 'results']:
                if field in search_result:
                    items = search_result[field]
                    assert isinstance(items, list), f"{field} should be a list"
                    total_results += len(items)
            
            print(f": {total_results}")
            
            assert total_results > 0, \
                "Search should return at least one result when resources exist"
            
            for field in ['resources', 'memories']:
                if field in search_result:
                    for item in search_result[field]:
                        if 'score' in item:
                            assert 0 <= item['score'] <= 1, \
                                f"Score should be between 0 and 1, got {item['score']}"
            
            print(f" ")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
