from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from .models import Post, Ticket, News
User = get_user_model()

@override_settings(SECURE_SSL_REDIRECT=False, SESSION_COOKIE_SECURE=False, CSRF_COOKIE_SECURE=False, REGISTRATION_OPEN=True)
class PortalTests(TestCase):
    def setUp(self):
        cache.clear()
        self.user = User.objects.create_user(username="alice", password="Strong-local-test-password-42!")
        self.other = User.objects.create_user(username="bob", password="Strong-local-test-password-43!")
    def test_static_routes_and_private_files(self):
        for url in ("/","/project/","/downloads/","/faq/","/news/","/robots.txt","/sitemap.xml"):
            self.assertEqual(self.client.get(url).status_code,200,url)
        self.assertEqual(self.client.get("/db.sqlite3").status_code,404)
        self.assertEqual(self.client.get("/.env").status_code,404)
    def test_registration_login_and_logout(self):
        r=self.client.post(reverse("account"),{"action":"register","username":"newuser","password1":"Strong-local-test-password-999!","password2":"Strong-local-test-password-999!"})
        self.assertEqual(r.status_code,302)
        self.assertTrue(User.objects.filter(username="newuser").exists())
        self.assertEqual(self.client.get(reverse("signout")).status_code,405)
        self.assertEqual(self.client.post(reverse("signout")).status_code,302)
        self.assertEqual(self.client.post(reverse("account"),{"action":"login","username":"alice","password":"Strong-local-test-password-42!"}).status_code,302)
    def test_closed_registration(self):
        with self.settings(REGISTRATION_OPEN=False):
            self.assertEqual(self.client.post(reverse("account"),{"action":"register"}).status_code,403)
    def test_csrf(self):
        c=Client(enforce_csrf_checks=True)
        self.assertEqual(c.post(reverse("account"),{"action":"login"}).status_code,403)
    def test_community_moderation(self):
        self.assertEqual(self.client.post(reverse("community"),{"title":"hidden","body":"test"}).status_code,403)
        self.client.force_login(self.user)
        self.assertEqual(self.client.post(reverse("community"),{"title":"pending title","body":"<script>alert(1)</script>","approved":True}).status_code,302)
        post=Post.objects.get(title="pending title")
        self.assertFalse(post.approved)
        self.assertNotContains(self.client.get(reverse("community")),"pending title")
        post.approved=True
        post.save()
        self.assertContains(self.client.get(reverse("community")),"&lt;script&gt;")
    def test_ticket_privacy(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.post(reverse("support"),{"subject":"private Alice ticket","body":"private body","owner":self.other.pk}).status_code,302)
        ticket=Ticket.objects.get()
        self.assertEqual(ticket.owner,self.user)
        self.assertContains(self.client.get(reverse("support")),"private Alice ticket")
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get(reverse("support")),"private Alice ticket")
    def test_news_publication(self):
        entry=News.objects.create(title="draft title",summary="summary",body="body")
        self.assertEqual(self.client.get(reverse("news_detail",args=[entry.pk])).status_code,404)
        entry.published=True
        entry.save()
        self.assertContains(self.client.get(reverse("news")),"draft title")
        self.assertEqual(self.client.get(reverse("news_detail",args=[entry.pk])).status_code,200)
    def test_admin_requires_staff(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code,302)
