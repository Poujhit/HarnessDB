import pytest
import json
import uuid
import os
import shutil
from conftest import create_test_file


class TestRelationLink:
    """TC-R07 
    
    API
    - link(): POST /api/v1/relations/link
    - 
    - from_uri, to_uris, reason
    """
    
    def test_relation_link(self, api_client):
        """AB -> link(A, B) -> """
        random_id = str(uuid.uuid4())[:8]
        
        test_file_a, temp_dir_a = create_test_file(
            content=f"A {random_id}\nA\ntestA"
        )
        test_file_b, temp_dir_b = create_test_file(
            content=f"B {random_id}\nB\ntestB\nA"
        )
        
        try:
            response = api_client.add_resource(path=test_file_a, wait=True)
            assert response.status_code == 200
            add_data_a = response.json()
            assert add_data_a.get('status') == 'ok'
            uri_a = add_data_a.get('result', {}).get('root_uri')
            assert uri_a is not None
            print(f"A: {uri_a}")
            
            response = api_client.add_resource(path=test_file_b, wait=True)
            assert response.status_code == 200
            add_data_b = response.json()
            assert add_data_b.get('status') == 'ok'
            uri_b = add_data_b.get('result', {}).get('root_uri')
            assert uri_b is not None
            print(f"B: {uri_b}")
            
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            response = api_client.link(
                from_uri=uri_a,
                to_uris=[uri_b],
                reason=f" {random_id}"
            )
            
            if response.status_code == 200:
                link_data = response.json()
                assert link_data.get('status') == 'ok'
                print(f": {uri_a} -> {uri_b}")
            else:
                print(f"API: {response.status_code}")
            
            response = api_client.search("testA")
            assert response.status_code == 200
            
            search_data = response.json()
            assert search_data.get('status') == 'ok'
            assert 'result' in search_data
            
            search_result = search_data['result']
            
            assert 'memories' in search_result or 'resources' in search_result or 'results' in search_result
            
            found_a = False
            for field in ['resources', 'memories', 'results']:
                if field in search_result:
                    items = search_result[field]
                    for item in items:
                        if 'uri' in item and uri_a in item['uri']:
                            found_a = True
                            if 'relations' in item:
                                relations = item['relations']
                                print(f"A: {relations}")
                            break
            
            print(f" ")
        finally:
            if os.path.exists(temp_dir_a):
                shutil.rmtree(temp_dir_a)
            if os.path.exists(temp_dir_b):
                shutil.rmtree(temp_dir_b)
