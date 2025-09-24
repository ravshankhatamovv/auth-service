from rest_framework.throttling import SimpleRateThrottle, AnonRateThrottle

class IPBasedThrottle(SimpleRateThrottle):
    scope = "ip"

    def get_cache_key(self, request, view):
        return self.get_ident(request)  


class LoginRateThrottle(AnonRateThrottle):
    scope = "login"