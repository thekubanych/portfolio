from datetime import date


class PageViewMiddleware:
    """
    Автоматически считает просмотры портфолио.
    Игнорирует запросы к /api/ и /admin/ — считает только реальные посещения.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Считаем только GET запросы к корню (не к api/admin/static)
        skip = (
            request.method != 'GET' or
            request.path.startswith('/api/') or
            request.path.startswith('/admin/') or
            request.path.startswith('/static/') or
            request.path.startswith('/media/')
        )

        if not skip:
            self._record_view(request)

        return response

    def _record_view(self, request):
        try:
            from .models import PageView
            ip = self._get_ip(request)
            today = date.today()
            pv, created = PageView.objects.get_or_create(date=today)
            pv.count += 1
            if ip and ip not in pv.unique_ips:
                pv.unique_ips.append(ip)
            pv.save(update_fields=['count', 'unique_ips'])
        except Exception:
            pass  # никогда не ломаем сайт из-за счётчика

    def _get_ip(self, request):
        x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded:
            return x_forwarded.split(',')[0].strip()
        return request.META.get('REMOTE_ADDR', '')
