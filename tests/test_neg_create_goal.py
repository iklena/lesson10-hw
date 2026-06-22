import os
import pytest
import requests

from dotenv import load_dotenv
from pathlib import Path

current_dir = Path(__file__).parent
env_path = current_dir.parent / 'helper' / '.env'
load_dotenv(dotenv_path=env_path)

token = str(os.getenv("TOKEN"))
base_url = os.getenv("BASE_URL")
team = os.getenv("TEAM_ID")


@pytest.mark.parametrize('token_auth, goal_name, team_id, response_status, description', [
    (token, None, team, 500, 'Creation a goal with an empty Goal Name'),
    ('pk_invalid1234', 'goal_name_new', team, 401, 'Creation a goal with the invalid token'),
    (token,'test_name', None,400, 'Creation a goal with the empty team ID')
])


def test_neg_create_goal_request(token_auth, goal_name, team_id, response_status, description):

    headers_variable = {
        'Authorization': token_auth,
        'accept': 'application/json',
        'Content-Type': 'application/json'
    }
    response = requests.post(url=f"{base_url}/team/{team_id}/goal", headers=headers_variable, json={"name": goal_name})

    assert response.status_code == response_status

    print(description + ' is PASSED')