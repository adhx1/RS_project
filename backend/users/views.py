from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from .models import Profile
from .serializers import UserSerializer, ProfileSerializer
import PyPDF2
import io

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_CONTENT)

class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        profile, created = Profile.objects.get_or_create(user=request.user)
        serializer = ProfileSerializer(profile)
        return Response(serializer.data)

    def post(self, request):
        profile, created = Profile.objects.get_or_create(user=request.user)
        
        # Handle CV Upload and Skill Extraction
        cv_file = request.FILES.get('cv')
        if cv_file:
            # Extract skills from PDF
            try:
                reader = PyPDF2.PdfReader(io.BytesIO(cv_file.read()))
                text = ""
                for page in reader.pages:
                    text += page.extract_text()
                
                # Simple skill extraction (splitting by spaces/commas and checking common keywords)
                # In a real app, this would use NLP or a predefined skill list
                extracted_skills = self.extract_skills(text)
                
                # Update profile with extracted skills
                if extracted_skills:
                    current_skills = profile.skills.split(',') if profile.skills else []
                    new_skills = list(set(current_skills + extracted_skills))
                    profile.skills = ','.join(new_skills)
                
                profile.cv = cv_file
            except Exception as e:
                return Response({"error": f"Failed to parse CV: {e}"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = ProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def extract_skills(self, text):
        # Dummy skill extraction logic
        common_skills = ['python', 'django', 'react', 'javascript', 'mysql', 'css', 'html', 'java', 'c++', 'aws', 'docker', 'machine learning', 'data science']
        found = []
        text_lower = text.lower()
        for skill in common_skills:
            if skill in text_lower:
                found.append(skill.capitalize())
        return found
