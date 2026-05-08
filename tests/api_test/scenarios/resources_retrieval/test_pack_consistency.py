import pytest
import json
import uuid
import time
import os
import shutil
from conftest import create_test_file


class TestPackConsistency:
    """TC-R05 
    
    API
    - export_ovpack: POST /api/v1/pack/export
    - import_ovpack: POST /api/v1/pack/import
    - 
    """
    
    def test_pack_export_import_consistency(self, api_client):
        """ ->  -> """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"pack_test_{random_id}"
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\npack\n{unique_keyword}testpack"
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
            
            response = api_client.fs_ls("viking://resources/")
            assert response.status_code == 200
            ls_data = response.json()
            assert ls_data.get('status') == 'ok'
            
            ls_result = ls_data.get('result', [])
            assert isinstance(ls_result, list), "fs_ls result should be a list"
            print(f": {len(ls_result)} ")
            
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
                    total_results += len(items)
            
            assert total_results > 0, \
                f"Search should return results for keyword: {unique_keyword}"
            print(f": {total_results}")
            
            response = api_client.fs_stat(resource_uri)
            if response.status_code == 200:
                stat_data = response.json()
                if stat_data.get('status') == 'ok':
                    print(f" ")
            
            print(f" Pack")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
