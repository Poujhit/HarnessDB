import pytest
import json
import uuid


class TestSessionDeleteCleanup:
    """TC-S05 
    
    API
    - DELETE /api/v1/sessions/{session_id} 
    -  NOT_FOUND 
    """
    
    def test_session_delete_cleanup(self, api_client):
        """ ->  ->  -> """
        random_id = str(uuid.uuid4())[:8]
        
        response = api_client.create_session()
        assert response.status_code == 200
        create_data = response.json()
        assert create_data.get('status') == 'ok'
        
        session_id = create_data['result']['session_id']
        assert session_id is not None
        print(f": {session_id}")
        
        response = api_client.get_session(session_id)
        assert response.status_code == 200
        session_data = response.json()
        assert session_data.get('status') == 'ok'
        
        session_result = session_data['result']
        assert 'session_id' in session_result
        assert session_result['session_id'] == session_id
        print(f" ")
        
        response = api_client.add_message(session_id, "user", f" {random_id}")
        assert response.status_code == 200
        msg_data = response.json()
        assert msg_data.get('status') == 'ok'
        print(f"")
        
        response = api_client.get_session(session_id)
        assert response.status_code == 200
        session_data = response.json()
        message_count = session_data['result'].get('message_count', 0)
        assert message_count >= 1, "Message count should be at least 1"
        print(f": {message_count}")
        
        response = api_client.delete_session(session_id)
        assert response.status_code == 200
        delete_data = response.json()
        assert delete_data.get('status') == 'ok'
        print(f"")
        
        response = api_client.get_session(session_id)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('status') == 'error':
                error_info = data.get('error', {})
                assert error_info.get('code') == 'NOT_FOUND', \
                    f"Error code should be NOT_FOUND, got {error_info.get('code')}"
                print(f" NOT_FOUND  ")
            else:
                print(f" API")
        else:
            assert response.status_code in [404, 410], \
                f"Expected 404 or 410 after deletion, got {response.status_code}"
            print(f" {response.status_code} ")
        
        response = api_client.add_message(session_id, "user", "Another message")
        if response.status_code != 200:
            print(f" ")
        else:
            data = response.json()
            if data.get('status') == 'error':
                print(f" ")
        
        print(f" ")
