# degradation/middleware.py
class GracefulDegradationMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            return self.get_response(request)
        except Exception:
            key = f"{request.method}:{request.path}"
            strategy = ENDPOINT_STRATEGIES.get(key)

            if strategy:
                return JsonResponse(
                    strategy.fallback(request),
                    status=200
                )

            return JsonResponse(
                {"error": "Service unavailable"},
                status=503
            )
