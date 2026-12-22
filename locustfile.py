from locust import HttpUser, task , between
class RateLimitUser(HttpUser):
    wait_time=between(0,0.1)

    @task
    def test_ratio_limit(self):
        self.client.get("/api/test")
