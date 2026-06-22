import os

import requests
from dotenv import load_dotenv
from faker import Faker

load_dotenv()

token = str(os.getenv("TOKEN"))
base_url = os.getenv("BASE_URL")
team_Id = os.getenv("TEAM_ID")

fake = Faker()

class GoalsApiHelper:
    def __init__(self):
        self.token_auth = token
        self.url = base_url
        self.teamId = team_Id
        self.headers_variable = {
            'Authorization': self.token_auth,
            'accept': 'application/json',
            'Content-Type': 'application/json'
        }


    def update_goal(self, goal_id, name_upd):
        response = requests.put(url=f"{self.url}/goal/{goal_id}", headers=self.headers_variable, json = {"name": name_upd})
        return response

    def get_goal_info(self, goal_id):
        response = requests.get(url=f"{self.url}/goal/{goal_id}", headers=self.headers_variable)
        return response

    def create_goal(self, name):
        response = requests.post(url=f"{self.url}/team/{self.teamId}/goal", headers = self.headers_variable, json = {"name": name})
        return response

    def get_goals(self):
        response = requests.get(url=f"{self.url}/team/{self.teamId}/goal", headers = self.headers_variable)
        return response

    def delete_goal(self, goal_id):
        response = requests.delete(url=f"{self.url}/goal/{goal_id}", headers=self.headers_variable)
        return response


# export function createGoal(){
#      return cy.sendRequest('POST', `/team/${teamId}/goal`, {"name": faker.person.firstName() })
# }
#
#
# export function deleteGoal(goalId){
#     return cy.sendRequest('DELETE', `/goal/${goalId}`)
# }
#
# export function updateGoal(goalId){
#     const name = faker.person.firstName()
#     cy.wrap(name).as('nameAlias')
#     return cy.sendRequest('PUT', `/goal/${goalId}`, {"name": name})
# }
#
# export function getGoals(){
#     return cy.sendRequest('GET', `/team/${teamId}/goal`)
# }