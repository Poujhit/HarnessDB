import pytest
import json
import uuid
import time
import os
import shutil
from config import Config
from conftest import create_test_file


class TestAccountIsolation:
    """TC-ER03 
    
    
    Bugprocessed0
    
    
    1. processed
    2. 
    3. 
    """
    
    def test_processed_not_zero_after_resource_ops(self, api_client):
        """processed"""
        random_id = str(uuid.uuid4())[:8]
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\n\ntest"
        )
        
        try:
            print("\n" + "="*80)
            print("1: VikingDB")
            print("="*80)
            
            response = api_client.observer_vikingdb()
            assert response.status_code == 200, "observer_vikingdb should succeed"
            observer_data_initial = response.json()
            assert observer_data_initial.get('status') == 'ok', "status should be ok"
            
            observer_initial = observer_data_initial.get('result', {})
            initial_processed = observer_initial.get('processed', 0)
            print(f" processed : {initial_processed}")
            
            print("\n" + "="*80)
            print("2: ")
            print("="*80)
            
            search_query = "test"
            response = api_client.search(search_query)
            assert response.status_code == 200, "search should succeed"
            search_data_initial = response.json()
            assert search_data_initial.get('status') == 'ok', "search status should be ok"
            
            search_result_initial = search_data_initial.get('result', {})
            has_memories_initial = 'memories' in search_result_initial
            has_resources_initial = 'resources' in search_result_initial
            assert has_memories_initial or has_resources_initial, "search should return memories or resources"
            print(" ")
            
            print("\n" + "="*80)
            print("3: ")
            print("="*80)
            
            print("...")
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200, "add_resource should succeed"
            add_data = response.json()
            assert add_data.get('status') == 'ok', "add_resource status should be ok"
            
            print("...")
            response = api_client.wait_processed()
            assert response.status_code == 200
            time.sleep(2)
            
            print("\n" + "="*80)
            print("4:  - processed")
            print("="*80)
            
            response = api_client.observer_vikingdb()
            assert response.status_code == 200
            observer_data_mid = response.json()
            assert observer_data_mid.get('status') == 'ok'
            
            observer_mid = observer_data_mid.get('result', {})
            mid_processed = observer_mid.get('processed', 0)
            print(f" processed : {mid_processed}")
            
            if initial_processed > 0:
                assert mid_processed > 0, f"Processed should remain > 0, got {mid_processed}!"
            
            response = api_client.search(search_query)
            assert response.status_code == 200, "search should still work"
            search_data_mid = response.json()
            assert search_data_mid.get('status') == 'ok', "search status should still be ok"
            
            search_result_mid = search_data_mid.get('result', {})
            has_memories_mid = 'memories' in search_result_mid
            has_resources_mid = 'resources' in search_result_mid
            assert has_memories_mid or has_resources_mid, "search should still return results"
            print(" ")
            
            print("\n" + "="*80)
            print("5: ")
            print("="*80)
            
            for i in range(3):
                query = f"test query {i} {random_id}"
                print(f" {i+1}: {query}")
                response = api_client.search(query)
                assert response.status_code == 200
                search_data = response.json()
                assert search_data.get('status') == 'ok'
            
            print("\n" + "="*80)
            print("6: ")
            print("="*80)
            
            response = api_client.observer_vikingdb()
            assert response.status_code == 200
            observer_data_final = response.json()
            assert observer_data_final.get('status') == 'ok'
            
            observer_final = observer_data_final.get('result', {})
            final_processed = observer_final.get('processed', 0)
            print(f" processed : {final_processed}")
            
            
            if initial_processed > 0:
                assert final_processed > 0, f" FAILED: Processed count dropped to ZERO! Initial: {initial_processed}, Final: {final_processed}"
            
            response = api_client.search(search_query)
            assert response.status_code == 200, " FAILED: Search request failed"
            final_search_data = response.json()
            assert final_search_data.get('status') == 'ok', " FAILED: Search status not ok"
            
            final_search_result = final_search_data.get('result', {})
            has_memories_final = 'memories' in final_search_result
            has_resources_final = 'resources' in final_search_result
            assert has_memories_final or has_resources_final, " FAILED: Search returns no results"
            
            print("\n" + "="*80)
            print(f" TEST PASSED! ")
            print(f"   -  processed: {initial_processed}")
            print(f"   -  processed: {final_processed}")
            print(f"   - ")
            if initial_processed > 0:
                print(f"   - Processed  ")
            print("="*80)
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
    
    def test_consecutive_health_checks(self, api_client):
        """"""
        for i in range(5):
            response = api_client.is_healthy()
            assert response.status_code == 200
            health_data = response.json()
            assert health_data.get('status') == 'ok'
            time.sleep(0.5)
        
        response = api_client.observer_vikingdb()
        observer_data = response.json()
        observer = observer_data.get('result', {})
        processed = observer.get('processed', 0)
        assert processed >= 0, "Processed should not be negative"
