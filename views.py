class LightweightProfileFallback(DegradationStrategy):
    def fallback(self, request):
        return {
            "username": "guest",
            "features": ["basic"]
        }
