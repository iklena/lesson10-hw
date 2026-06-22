from pytest_steps import test_steps
from faker import Faker

from helper.goals_api_helper import GoalsApiHelper

fake = Faker()

@test_steps('Create a goal', 'Delete the goal')

def test_create_delete_goal_request():

    goal_helper = GoalsApiHelper()

    goal_name = f"test_{fake.word()}"
    response_post_goal = goal_helper.create_goal(goal_name)

    print('Check a Status Code create_goal_request: ', response_post_goal.status_code)
    assert response_post_goal.status_code == 200
    assert response_post_goal.json()['goal']['name'] == goal_name

    goal_n_id = response_post_goal.json()['goal']['id']
    print(f"The goal is created. ID is {goal_n_id}, Name is {response_post_goal.json()['goal']['name']}")

    yield

    response_delete_goal = goal_helper.delete_goal(goal_n_id)
    print('Check a Status Code delete_goal_request: ', response_delete_goal.status_code)
    assert response_delete_goal.status_code == 200
    print('The goal is deleted. ID is ' + goal_n_id)

    yield