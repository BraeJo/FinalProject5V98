from django.db import models


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('chatbot', 'Chatbot'),
        ('agent', 'Agent Workflow'),
        ('langchain', 'LangChain'),
        ('media', 'Media / AI Studio'),
        ('ml', 'Machine Learning'),
        ('django', 'Django'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=300, help_text="One-sentence summary")
    business_problem = models.TextField()
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    tools_used = models.CharField(max_length=500, help_text="Comma-separated list of tools")
    key_features = models.TextField(help_text="Key features, one per line")
    role_contribution = models.TextField(verbose_name="Your Role / Contribution")
    challenges = models.TextField(verbose_name="Biggest Challenge")
    lessons_learned = models.TextField(verbose_name="What You Learned")
    image = models.CharField(max_length=500, blank=True, help_text="Path or URL to screenshot")
    github_link = models.URLField(blank=True)
    demo_link = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def tools_list(self):
        return [t.strip() for t in self.tools_used.split(',')]

    def features_list(self):
        return [f.strip() for f in self.key_features.split('\n') if f.strip()]


class Skill(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100, help_text="e.g. Languages, Frameworks, AI/ML, Tools")
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='intermediate')
    icon_class = models.CharField(max_length=100, blank=True, help_text="Bootstrap icon class")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['category', 'order', 'name']

    def __str__(self):
        return f"{self.name} ({self.category})"


class Experience(models.Model):
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    start_date = models.CharField(max_length=50)
    end_date = models.CharField(max_length=50, default="Present")
    description = models.TextField()
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.title} at {self.organization}"
