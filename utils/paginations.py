from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class MyPageNumberPagination(PageNumberPagination):
    """
    ?page=1&size=3
    """
    page_size_query_param = 'size'
    page_size = 2
    max_page_size = 50

    def get_paginated_response(self, data):
        return Response({
            "pagination": {
                "total": self.page.paginator.count,
                "size": self.get_page_size(self.request),
                "page": self.page.number,
            },
            "results": data,
        })
