from rest_framework import permissions

class IsRecruiter(permissions.BasePermission):

    def has_permission(self, request):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'RECRUITER')

class IsCandidate(permissions.BasePermission):

    def has_permission(self, request):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'CANDIDATE')