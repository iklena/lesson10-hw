from pytest_steps import test_steps
from faker import Faker

from helper.goals_api_helper import GoalsApiHelper

fake = Faker()

@test_steps('Create a goal', 'Update the goal', 'Get the goal info', 'Delete the goal')

def test_put_goal_request():

    goal_helper = GoalsApiHelper()

    goal_name = f"test_{fake.word()}"
    response_post_goal = goal_helper.create_goal(goal_name)

    print('Check a Status Code create_goal_request: ', response_post_goal.status_code)
    assert response_post_goal.status_code == 200
    assert response_post_goal.json()['goal']['name'] == goal_name

    goal_id = response_post_goal.json()['goal']['id']
    print(f"The goal is created. ID is {goal_id}, Name is {response_post_goal.json()['goal']['name']}")

    yield

    name_upd = f"test_{fake.word()}"
    response_put_goal = goal_helper.update_goal(goal_id, name_upd)

    assert response_put_goal.status_code == 200
    assert response_put_goal.json()['goal']['id'] == goal_id
    assert response_put_goal.json()['goal']['name'] == name_upd

    print('Check a Status Code get_goal_info: ', response_put_goal.status_code)
    print(f"New name is {name_upd}")

    print(f"The goal contains the updated name: ID is {response_put_goal.json()['goal']['id']}, Name is {response_put_goal.json()['goal']['name']}")

    yield

    response_get_goal_info = goal_helper.get_goal_info(goal_id)

    assert response_get_goal_info.status_code == 200
    assert response_get_goal_info.json()['goal']['name'] == name_upd

    print(f"The goal contains the updated name: ID is {response_get_goal_info.json()['goal']['id']}, Name is {response_get_goal_info.json()['goal']['name']}")

    yield

    response_delete_goal = goal_helper.delete_goal(goal_id)
    print('Check a Status Code delete_goal_request: ', response_delete_goal.status_code)

    assert response_delete_goal.status_code == 200

    print('The goal is deleted. ID is ' + goal_id)

    yield