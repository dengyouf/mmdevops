import json
from re import search

from rest_framework import filters
from rest_framework.generics import GenericAPIView
from rest_framework.views import APIView, Request, Response
from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from enum import Enum


class MenuIcon(Enum):
    # 用户管理相关
    USER = "User"
    AVATAR = "Avatar"
    USER_FILLED = "UserFilled"

    # 文档/管理相关
    DOCUMENT = "Document"
    DOCUMENT_CHECKED = "DocumentChecked"
    FILES = "Files"
    FOLDER = "Folder"

    # 设置/权限相关
    SETTING = "Setting"
    LOCK = "Lock"
    KEY = "Key"

    # 工具类
    TOOLS = "Tools"
    GRID = "Grid"
    LIST = "List"

    # 通用
    HOME = "Home"
    MENU = "Menu"
    BELL = "Bell"
    EXPAND = "Expand"


class MenuItem(dict):
    def __init__(self, id, name: str, path: str = None, icon: MenuIcon = MenuIcon.DOCUMENT):
        super().__init__()
        self["id"] = id
        self["name"] = name
        self["path"] = path
        self["children"] = []
        self["icon"] = icon.value

    def append(self, child):
        if isinstance(child, MenuItem):
            self["children"].append(child)
        elif isinstance(child, (list, tuple)):
            self["children"].extend(child)
        else:
            raise TypeError("child is not a MenuItem")
        return self


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def menu_list(request):
    menulist = []
    from django.contrib.auth.models import User
    user: User = request.user

    # 超级管理员菜单
    if user.is_superuser:
        # 用户管理（使用 USER 图标）
        item1 = MenuItem(1, "用户管理", icon=MenuIcon.USER)
        item1.append(MenuItem(101, "用户列表", "/users", icon=MenuIcon.AVATAR))
        item1.append(MenuItem(102, "角色管理", "/users/roles", icon=MenuIcon.USER_FILLED))
        item1.append(MenuItem(103, "权限管理", "/users/perms", icon=MenuIcon.LOCK))
        menulist.append(item1)

        # 系统管理（可选，额外添加）
        item3 = MenuItem(3, "系统管理", icon=MenuIcon.SETTING)
        item3.append(MenuItem(301, "系统设置", "/system/settings", icon=MenuIcon.TOOLS))
        item3.append(MenuItem(302, "操作日志", "/system/logs", icon=MenuIcon.DOCUMENT))
        menulist.append(item3)

    # 通用菜单（所有登录用户可见）
    item2 = MenuItem(2, "业务管理", icon=MenuIcon.FOLDER)
    item2.append([
        MenuItem(201, "XX管理", "/xx", icon=MenuIcon.DOCUMENT),
        MenuItem(202, "YY管理", "/xx/yy", icon=MenuIcon.FILES),
        MenuItem(203, "ZZ管理", "/xx/zz", icon=MenuIcon.GRID)
    ])
    menulist.append(item2)

    return Response(menulist)