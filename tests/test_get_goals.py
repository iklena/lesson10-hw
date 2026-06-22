from pytest_steps import test_steps
from faker import Faker

from helper.goals_api_helper import GoalsApiHelper
fake = Faker()


@test_steps('Create 2 goals', 'Get goals', 'Delete all goals')

def test_get_goals_request():
    global goal_name
    goal_helper = GoalsApiHelper()

    for i in range(2):

        goal_name = f"test_{fake.word()}"

        # print(goal_name)
        response_post_goal = goal_helper.create_goal(goal_name)

        assert response_post_goal.status_code == 200
        assert response_post_goal.json()['goal']['name'] == goal_name

        print(f"The goal is created. ID is {response_post_goal.json()['goal']['id']}, Name is {response_post_goal.json()['goal']['name']}")

    yield

    response_get_goals = goal_helper.get_goals()

    print('Check a Status Code get_goals_request: ', response_get_goals.status_code)
    assert response_get_goals.status_code == 200

    goals_array = response_get_goals.json()['goals']

    l = len(goals_array)

    assert goals_array[l-1]['name'] == goal_name

    print('Goal has the correct name')

    yield

    for goal in goals_array:
        # print(f"{response_get_goals.json()['goals'][j]['id']}")
        response_delete_goal = goal_helper.delete_goal(goal['id'])
        print('Check a Status Code delete_goal_request: ', response_delete_goal.status_code)
        assert response_delete_goal.status_code == 200

    yield