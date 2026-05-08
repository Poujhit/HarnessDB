import pytest
import json
import uuid
import os
from conftest import create_test_file


class TestSemanticRetrieval:
    """TC-R01 """
    
    def test_semantic_retrieval_end_to_end(self, api_client):
        """ ->  -> """
        random_id = str(uuid.uuid4())[:8]
        unique_keyword = f"unique_keyword_{random_id}"
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\n\n{unique_keyword}test"
        )
        
        try:
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200
            
            add_data = response.json()
            assert add_data.get('status') == 'ok'
            
            add_result = add_data.get('result', {})
            assert 'root_uri' in add_result or 'resource_id' in add_result, \
                "Add resource should return root_uri or resource_id"
            
            added_resource_uri = add_result.get('root_uri') or add_result.get('resource_id')
        
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            search_query = unique_keyword
            response = api_client.find(search_query)
            assert response.status_code == 200
            
            search_data = response.json()
            assert search_data.get('status') == 'ok'
            assert 'result' in search_data
            
            search_result = search_data['result']
            
            found_added_resource = False
            total_results = 0
            
            for field in ['resources', 'memories', 'matches']:
                if field in search_result:
                    items = search_result[field]
                    assert isinstance(items, list), f"{field} should be a list"
                    total_results += len(items)
                    
                    for item in items:
                        assert 'score' in item or 'uri' in item, \
                            "Each search result should have score or uri"
                        
                        if 'uri' in item and added_resource_uri:
                            if added_resource_uri in item['uri']:
                                found_added_resource = True
            
            print(f"Total search results: {total_results}")
            
            if added_resource_uri:
                assert found_added_resource, \
                    f"Search result should contain the added resource: {added_resource_uri}. " \
                    f"This indicates that the resource was not correctly indexed or the search algorithm has issues."
            
            for field in ['resources', 'memories', 'matches']:
                if field in search_result:
                    items = search_result[field]
                    for item in items:
                        if 'score' in item:
                            assert 0 <= item['score'] <= 1, \
                                f"Score should be between 0 and 1, got {item['score']}"
            
            response = api_client.find("test")
            assert response.status_code == 200
            general_search_data = response.json()
            assert general_search_data.get('status') == 'ok'
            
            general_search_result = general_search_data.get('result', {})
            general_total = 0
            for field in ['resources', 'memories', 'matches']:
                if field in general_search_result:
                    general_total += len(general_search_result[field])
            
            print(f"General search results: {general_total}")
            
            response = api_client.fs_ls("viking://")
            assert response.status_code == 200
            ls_data = response.json()
            assert ls_data.get('status') == 'ok'
            
            ls_result = ls_data.get('result', [])
            print(f"Total resources in root: {len(ls_result)}")
            
            response = api_client.is_healthy()
            assert response.status_code == 200
            health_data = response.json()
            assert health_data.get('status') == 'ok'
            print(" System is healthy")
            
            print(" Semantic retrieval test passed")
        finally:
            import shutil
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
