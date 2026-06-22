import os
import pytest
import requests

from dotenv import load_dotenv
from pathlib import Path
from helper.goals_api_helper import GoalsApiHelper

current_dir = Path(__file__).parent
env_path = current_dir.parent / 'helper' / '.env'
load_dotenv(dotenv_path=env_path)

token = str(os.getenv("TOKEN"))
base_url = os.getenv("BASE_URL")
team = os.getenv("TEAM_ID")


@pytest.fixture(scope="function")
def goal_helper():
    return GoalsApiHelper()


@pytest.fixture(scope="function")
def created_goal_id(goal_helper):

    goal_name = 'test_goal'
    response_post_goal = goal_helper.create_goal(goal_name)

    goal_id = response_post_goal.json()['goal']['id']

    yield goal_id

    goal_helper.delete_goal(goal_id)


@pytest.mark.parametrize('token_auth, goal, response_status, description', [
    (token, '', 404, 'Get the goal info with the empty goal ID'),
    ('pk_invalid1234', 'created_goal_id', 401, 'Get the goal info with the invalid token'),
    (token,'test_id', 404, 'Get the goal info with the incorrect goal ID'),
])


def test_neg_get_goal_info_request(goal_helper, created_goal_id, token_auth, goal, response_status, description):


    headers_variable = {
        'Authorization': token_auth,
        'accept': 'application/json',
        'Content-Type': 'application/json'
    }
    response = requests.get(url=f"{base_url}/goal/{goal}", headers=headers_variable)

    assert response.status_code == response_status

    print(description + ' is PASSED')