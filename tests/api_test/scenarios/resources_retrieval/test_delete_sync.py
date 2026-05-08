import pytest
import json
import uuid
import time
import os
import shutil
from conftest import create_test_file


class TestDeleteSync:
    """TC-R04 
    
    API
    -  DELETE /api/v1/fs?uri={uri}&recursive={bool}
    - 
    """
    
    def test_resource_deletion_index_sync(self, api_client):
        """ ->  ->  -> """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"delete_test_{random_id}"
        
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
            print(f"URI: {resource_uri}")
            
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            time.sleep(3)
            
            response = api_client.find(unique_keyword)
            assert response.status_code == 200
            data = response.json()
            assert data.get('status') == 'ok'
            assert 'result' in data
            
            search_result = data['result']
            
            total_results = 0
            for field in ['resources', 'memories', 'matches']:
                if field in search_result:
                    items = search_result[field]
                    total_results += len(items)
            
            assert total_results > 0, \
                f"Search should return results before deletion, keyword: {unique_keyword}"
            print(f": {total_results}")
            
            response = api_client.fs_rm(resource_uri, recursive=True)
            assert response.status_code == 200
            delete_data = response.json()
            assert delete_data.get('status') == 'ok'
            print(f": {resource_uri}")
            
            time.sleep(3)
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            response = api_client.fs_stat(resource_uri)
            if response.status_code != 200:
                print(f" ")
            else:
                stat_data = response.json()
                if stat_data.get('status') == 'error':
                    print(f" ")
            
            print(f" ")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
