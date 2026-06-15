from urllib.request import Request

from django.http import Http404
from django_filters.rest_framework import filters
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import UserProfile
from .serializers import UserProfileSerializer
from  utils.paginations import MyPageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
# from rest_framework import filters
from rest_framework.decorators import  action


from rest_framework.permissions import BasePermission
class IsSuperUser(BasePermission):
    def has_object_permission(self, request, view, obj):
        return  bool(request.user and request.user.is_superuser)


class UserViewSet(ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    # permission_classes = [IsAuthenticated, IsAdminUser]
    # 要去是管理员才能操作
    permission_classes = [IsSuperUser]

    pagination_class = MyPageNumberPagination
    # 过滤查询
    # 精确匹配 不符合模糊查询 /users/?page=1&size=6&username=dengyouf
    # filter_backends = [DjangoFilterBackend]
    # filterset_fields = ["username", "email"] # username="dengyouf"&email="dengyouf@qq.com"

    # 模糊查询 /users/?page=1&size=6&search=deng
    # filter_backends = [filters.SearchFilter]
    search_fields = ['username', 'email']


    # 安全，为了仅更新我们想要用户更新的字段，所以重写partial_update
    def partial_update(self, request, *args, **kwargs):
        blacklist_fields = ['id', 'username', 'password']
        for name in blacklist_fields:
            request.data.pop(name,None )
        kwargs['partial'] = True
        return super().partial_update(request, *args, **kwargs)

    # 禁止删除pk=1的用户
    def get_object(self):
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        if self.request.method.lower() == 'delete':
            pk = self.kwargs[lookup_url_kwarg]
            if pk == 1 or pk == "1":
                raise Http404
        return super().get_object()

    # def get_queryset(self):
    #     queryset = super().get_queryset()
    #     username = self.request.query_params.get('username', None)
    #     if username:
    #         queryset = self.queryset.filter(username__icontains=username)
    #     return queryset

    # 现有的urls/列表页和详情页无法满足我们的需求，所以使用额外的装饰漆来装饰Viewset中的方法
    @action(url_path='whoami',methods=['get'], detail=False, permission_classes=[IsAuthenticated])
    def whoami(self,request:Request):
        user:UserProfile = request.user
        print(user.username, user.pk, user.email, user.phone)
        return Response({"id": user.pk, 'username':user.username})
