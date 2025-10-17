from rest_framework.pagination import LimitOffsetPagination as BaseLimitOffsetPagination


class LimitOffsetPagination(BaseLimitOffsetPagination):
    def get_next_link(self):
        if self.offset + self.limit >= self.count:
            return False

        return True

    def get_previous_link(self):
        if self.offset <= 0:
            return False

        return True
