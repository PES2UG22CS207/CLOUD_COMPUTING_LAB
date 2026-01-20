from locust import HttpUser, task, between

class EventsUser(HttpUser):
    """
    Simulates a user accessing the events endpoint.
    """

    # Realistic wait time between requests
    wait_time = between(1, 2)

    @task
    def view_events(self):
        # Named request helps in Locust UI reports
        self.client.get(
            "/events",
            params={"user": "locust_user"},
            name="View Events"
        )