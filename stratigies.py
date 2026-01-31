# degradation/strategies.py
class DegradationStrategy:

    def fallback(self, request):
        raise NotImplementedError

class CachedFallback(DegradationStrategy):
    def fallback(self, request):
        return {
            "source": "CACHE",
            "data": []
        }
