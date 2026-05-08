import pytest
import json
import uuid
import time
import os
import shutil
from conftest import create_test_file


class TestResourceSwap:
    """TC-R02 
    
    API URI  add_resource() 
    ""
     target target 
    """
    
    def test_resource_incremental_update(self, api_client):
        """ ->  -> """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"incremental_{random_id}"
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\n\n{unique_keyword}test"
        )
        
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200
            
            add_data = response.json()
            assert add_data.get('status') == 'ok'
            
            add_result = add_data.get('result', {})
            assert 'root_uri' in add_result, "Add resource should return root_uri"
            root_uri = add_result['root_uri']
            print(f"root_uri: {root_uri}")
            
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            time.sleep(3)
            
            response = api_client.find(unique_keyword)
            assert response.status_code == 200
            
            search_data = response.json()
            assert search_data.get('status') == 'ok'
            assert 'result' in search_data
            
            search_result = search_data['result']
            
            total_results = 0
            for field in ['resources', 'memories', 'matches']:
                if field in search_result:
                    items = search_result[field]
                    assert isinstance(items, list), f"{field} should be a list"
                    total_results += len(items)
            
            assert total_results > 0, \
                f"Search should return results for keyword: {unique_keyword}"
            
            print(f" : {total_results}")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
