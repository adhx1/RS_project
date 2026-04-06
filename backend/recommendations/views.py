from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from .engine import RecommendationEngine
from users.models import Profile

class RecommendationView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        try:
            profile = Profile.objects.get(user=request.user)
            if not profile.skills:
                return Response({"message": "Please update your profile skills first to get recommendations."}, status=200)
            
            engine = RecommendationEngine(profile)
            recommendations = engine.get_recommendations()
            return Response(recommendations)
        except Profile.DoesNotExist:
            return Response({"error": "Profile not found."}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
