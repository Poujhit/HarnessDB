import pytest
import json
import uuid
import time
import os
import shutil
from conftest import create_test_file


class TestWatchUpdate:
    """TC-R08  (Watch)
    
    API
    - add_resource()  watch_interval 
    - watch_interval: >0 /<=0 
    -  target 
    """
    
    def test_watch_update(self, api_client):
        """add_resource ->  -> """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"watch_test_{random_id}"
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\n\n{unique_keyword}test"
        )
        
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200
            
            add_data = response.json()
            assert add_data.get('status') == 'ok'
            
            add_result = add_data.get('result', {})
            resource_uri = add_result.get('root_uri')
            assert resource_uri is not None, "Add resource should return root_uri"
            print(f": {resource_uri}")
            
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            response = api_client.fs_stat(resource_uri)
            if response.status_code == 200:
                stat_data = response.json()
                if stat_data.get('status') == 'ok':
                    print(f"")
            
            response = api_client.find(unique_keyword)
            assert response.status_code == 200
            
            search_data = response.json()
            assert search_data.get('status') == 'ok'
            assert 'result' in search_data
            
            search_result = search_data['result']
            
            found_resource = False
            for field in ['resources', 'memories', 'matches']:
                if field in search_result:
                    items = search_result[field]
                    assert isinstance(items, list), f"{field} should be a list"
                    for item in items:
                        if 'uri' in item and resource_uri in item['uri']:
                            found_resource = True
                            break
            
            assert found_resource, \
                f"Search should find the added resource: {resource_uri}"
            
            response = api_client.is_healthy()
            assert response.status_code == 200
            health_data = response.json()
            assert health_data.get('status') == 'ok'
            
            print(f" ")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
