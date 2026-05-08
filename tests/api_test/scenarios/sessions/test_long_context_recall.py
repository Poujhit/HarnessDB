import pytest
import json
import uuid
import os
import shutil
from conftest import create_test_file


class TestLongContextRecall:
    """TC-S04  (Recall)
    
    API
    - commit
    - get_session_context() 
    - search() 
    """
    
    def test_long_context_recall(self, api_client):
        """add_msg(Turn 1..5) -> commit ->  -> search"""
        random_id = str(uuid.uuid4())[:8]
        specific_content = f"_{random_id}"
        
        test_file_path, temp_dir = create_test_file(
            content=f" {random_id}\n\ntest\n{specific_content}"
        )
        
        try:
            response = api_client.create_session()
            assert response.status_code == 200
            create_data = response.json()
            assert create_data.get('status') == 'ok'
            
            session_id = create_data['result']['session_id']
            assert session_id is not None
            print(f": {session_id}")
            
            added_messages = 0
            for i in range(1, 6):
                if i == 3:
                    message = f"3{specific_content}"
                else:
                    message = f"{i} {random_id}"
                
                response = api_client.add_message(session_id, "user", message)
                assert response.status_code == 200
                msg_data = response.json()
                assert msg_data.get('status') == 'ok'
                added_messages += 1
            
            print(f" {added_messages} ")
            
            response = api_client.get_session(session_id)
            assert response.status_code == 200
            session_info = response.json()
            assert session_info.get('status') == 'ok'
            message_count = session_info['result'].get('message_count', 0)
            assert message_count == added_messages, \
                f"Message count should be {added_messages}, got {message_count}"
            print(f": {message_count}")
            
            response = api_client.session_commit(session_id)
            assert response.status_code == 200
            commit_data = response.json()
            assert commit_data.get('status') == 'ok'
            
            commit_result = commit_data['result']
            assert commit_result.get('archived') == True, "Messages should be archived"
            print(f"archived=True")
            
            task_id = commit_result.get('task_id')
            if task_id:
                task_result = api_client.wait_for_task(task_id, timeout=60.0)
                task_status = task_result.get('status')
                assert task_status == 'completed', \
                    f"Task should complete successfully, got status: {task_status}"
                print(f": {task_status}")
            
            response = api_client.get_session(session_id)
            assert response.status_code == 200
            session_info = response.json()
            commit_count = session_info['result'].get('commit_count', 0)
            assert commit_count >= 1, \
                f"Commit count should be at least 1, got {commit_count}"
            print(f"commit_count: {commit_count}")
            
            response = api_client.add_resource(path=test_file_path, wait=True)
            assert response.status_code == 200
            
            response = api_client.wait_processed()
            assert response.status_code == 200
            
            search_query = specific_content
            response = api_client.search(search_query)
            assert response.status_code == 200
            
            search_data = response.json()
            assert search_data.get('status') == 'ok'
            assert 'result' in search_data
            
            search_result = search_data['result']
            assert 'memories' in search_result or 'resources' in search_result or 'results' in search_result
            
            print(f" ")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
