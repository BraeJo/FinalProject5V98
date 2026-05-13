from django.core.management.base import BaseCommand
from portfolio.models import Project, Skill, Experience


class Command(BaseCommand):
    help = 'Load sample portfolio data (6 required projects, skills, experience)'

    def handle(self, *args, **options):
        # ── PROJECTS ──
        projects_data = [
            {
                'title': 'AI Policy Chatbot',
                'slug': 'chatbot-project',
                'summary': 'A RAG-powered chatbot that answers questions about university policies using natural language.',
                'business_problem': (
                    'University staff spend hours searching through lengthy policy documents to find answers '
                    'about travel reimbursement, procurement rules, and expense guidelines. This leads to '
                    'inconsistent policy application, wasted time, and frustrated employees who often resort '
                    'to emailing administrators for simple questions.'
                ),
                'category': 'chatbot',
                'tools_used': 'Python, Streamlit, LangChain, OpenAI API, ChromaDB, PyPDF',
                'key_features': (
                    'Natural language question answering over policy PDFs\n'
                    'Retrieval-Augmented Generation (RAG) for accurate, sourced answers\n'
                    'Chat history with context-aware follow-up questions\n'
                    'Source citation showing which policy document was referenced\n'
                    'Baylor-branded UI with green and gold color scheme'
                ),
                'role_contribution': (
                    'Sole developer — designed the RAG architecture, built the document ingestion pipeline '
                    'to chunk and embed policy PDFs, implemented the Streamlit frontend with Baylor branding, '
                    'and tuned the retrieval chain for accuracy. Also prepared the system for Azure deployment '
                    'with Docker containerization and environment variable configuration.'
                ),
                'challenges': (
                    'The biggest challenge was getting the retrieval accuracy right. Early versions would '
                    'pull irrelevant chunks from the wrong policy document, leading to misleading answers. '
                    'I had to experiment with chunk sizes, overlap settings, and the number of retrieved '
                    'documents (k parameter) to find the sweet spot where answers were both accurate and comprehensive.'
                ),
                'lessons_learned': (
                    'I learned that RAG systems are only as good as their document processing pipeline. '
                    'Garbage in, garbage out applies heavily here — how you chunk, embed, and index documents '
                    'determines answer quality more than the LLM model choice. I also learned the importance '
                    'of prompt engineering for constraining the model to only answer from retrieved context.'
                ),
                'github_link': 'https://github.com/BraeJo/FinalProject5V98',
                'demo_link': '',
                'order': 1,
            },
            {
                'title': 'n8n Multi-Agent Workflow',
                'slug': 'n8n-agent-workflow',
                'summary': 'An automated service intake system using n8n with AI-powered routing and structured data extraction.',
                'business_problem': (
                    'Small service businesses like handyman companies receive job requests through various channels '
                    '(calls, texts, web forms) with unstructured information. Manually parsing customer messages to '
                    'extract service type, address, preferred time, and urgency is time-consuming and error-prone, '
                    'leading to missed details and scheduling conflicts.'
                ),
                'category': 'agent',
                'tools_used': 'n8n, OpenAI API (o3-mini), Webhooks, JavaScript, JSON',
                'key_features': (
                    'Webhook-triggered intake that receives customer messages via POST request\n'
                    'AI-powered extraction of structured job data (service type, address, schedule, urgency)\n'
                    'JSON output parsing with error handling for malformed AI responses\n'
                    'Multi-agent architecture with specialized intake and routing agents\n'
                    'Automated response generation back to the webhook caller'
                ),
                'role_contribution': (
                    'Designed and built the entire n8n workflow from scratch — configured the webhook trigger, '
                    'wrote the AI prompt engineering for structured JSON extraction, built the JavaScript code '
                    'node for parsing AI output, and connected the response webhook. Tested the system with '
                    'various customer message formats to ensure robust extraction.'
                ),
                'challenges': (
                    'The hardest part was getting the AI to consistently return valid JSON without markdown '
                    'formatting or extra text. The o3-mini model would sometimes wrap responses in code fences '
                    'or add explanatory text. I solved this by being very explicit in the system prompt about '
                    'output format and adding a JavaScript parsing step to strip any formatting artifacts.'
                ),
                'lessons_learned': (
                    'I learned that agent workflows require careful error handling at every step — you cannot '
                    'assume the AI will always return perfectly formatted output. I also learned how powerful '
                    'no-code/low-code platforms like n8n are for prototyping AI agent systems quickly, and '
                    'how webhook-based architectures enable flexible integration with any frontend.'
                ),
                'github_link': 'https://github.com/BraeJo/FinalProject5V98',
                'demo_link': '',
                'order': 2,
            },
            {
                'title': 'LangChain Research Agent',
                'slug': 'langchain-agent-project',
                'summary': 'An intelligent research agent built with LangChain that can search, summarize, and synthesize information from multiple sources.',
                'business_problem': (
                    'Researchers and analysts spend significant time manually searching multiple sources, '
                    'reading through results, and synthesizing information into coherent summaries. This process '
                    'is repetitive and could be augmented with AI that can autonomously plan research steps, '
                    'execute searches, and compile findings.'
                ),
                'category': 'langchain',
                'tools_used': 'Python, LangChain, OpenAI API, Tavily Search API, LangSmith',
                'key_features': (
                    'Autonomous agent that plans and executes multi-step research tasks\n'
                    'Tool use with web search for retrieving current information\n'
                    'ReAct (Reasoning + Acting) framework for step-by-step problem solving\n'
                    'Conversation memory for follow-up questions and context retention\n'
                    'Structured output with sources and confidence levels'
                ),
                'role_contribution': (
                    'Built the LangChain agent from the ground up — defined custom tools, implemented the '
                    'ReAct agent loop, configured memory for multi-turn conversations, and integrated external '
                    'search APIs. Debugged agent behavior using LangSmith tracing to understand decision-making '
                    'patterns and optimize tool selection.'
                ),
                'challenges': (
                    'The agent would sometimes get stuck in loops, repeatedly calling the same search tool with '
                    'slightly different queries without making progress. I had to implement max iteration limits '
                    'and improve the system prompt to guide the agent toward synthesizing results rather than '
                    'endlessly searching for more information.'
                ),
                'lessons_learned': (
                    'I learned that building reliable AI agents is harder than it seems — the agent needs clear '
                    'instructions about when to stop searching and start synthesizing. LangSmith tracing was '
                    'invaluable for debugging agent behavior. I also gained a deep understanding of the ReAct '
                    'framework and how LLMs can be used as reasoning engines that orchestrate tool use.'
                ),
                'github_link': 'https://github.com/BraeJo/FinalProject5V98',
                'demo_link': '',
                'order': 3,
            },
            {
                'title': 'Google AI Studio — Video Generation with Flow',
                'slug': 'google-ai-studio-media',
                'summary': 'An AI video generation project using Google Flow and Veo 3.1 to recreate a classic movie scene with custom AI-generated characters, locations, and dialogue.',
                'business_problem': (
                    'Creating high-quality video content is traditionally expensive and time-consuming, requiring '
                    'cameras, actors, sets, and extensive post-production. Businesses and creators need accessible '
                    'ways to produce cinematic-quality video from simple text descriptions and reference images, '
                    'enabling rapid prototyping of creative concepts and marketing materials.'
                ),
                'category': 'media',
                'tools_used': 'Google Flow, Veo 3.1, Nano Banana (Image Generation), AI Prompting, Scenebuilder',
                'key_features': (
                    'Ingredients-to-Video workflow using AI-generated character and location images as inputs\n'
                    'Recreated a classic movie scene with a creative twist using custom AI characters\n'
                    'Multi-shot scene construction with consistent characters and dialogue using Scenebuilder\n'
                    'Advanced cinematic prompting techniques (crane shots, arc shots, camera movements)\n'
                    'Scene extension using Extend and Jump To for narrative continuity'
                ),
                'role_contribution': (
                    'Designed the full creative pipeline from concept to final video. Used Nano Banana to generate '
                    'consistent character images and location backgrounds as ingredients. Crafted detailed cinematic '
                    'prompts following the Veo 3.1 prompting guide to control camera angles, lighting, dialogue, '
                    'and emotion. Built multi-shot scenes using Scenebuilder with Extend transitions to create a '
                    'cohesive narrative sequence.'
                ),
                'challenges': (
                    'The biggest challenge was achieving consistency across multiple shots — keeping characters looking '
                    'the same from scene to scene required careful ingredient image selection and precise prompting. '
                    'Transitions between clips sometimes felt jarring, so I had to iterate on the Extend prompts and '
                    'use the arrange tool to remove clips that didn\'t flow naturally.'
                ),
                'lessons_learned': (
                    'I learned that AI video generation is all about prompt craft — the difference between a generic '
                    'result and a cinematic one comes down to specifying camera movements, lighting, emotion, and '
                    'dialogue with precision. The Ingredients-to-Video workflow showed how providing visual references '
                    'gives the model much stronger guidance than text alone. I also learned how Scenebuilder enables '
                    'multi-shot storytelling that feels like actual filmmaking.'
                ),
                'github_link': 'https://github.com/BraeJo/FinalProject5V98',
                'demo_link': '',
                'order': 4,
            },
            {
                'title': 'Teachable Machine — "What\'s in Your Bag?"',
                'slug': 'ml-scikit-learn-project',
                'summary': 'An image classification model built with Google Teachable Machine that identifies everyday objects — keys, wallet, and AirPods case — using webcam-trained data.',
                'business_problem': (
                    'Object recognition has practical applications in inventory management, accessibility tools, '
                    'and automation — but building image classifiers traditionally requires deep ML expertise and '
                    'large labeled datasets. Teachable Machine democratizes this by letting anyone train a model '
                    'through a browser using just a webcam, making ML accessible to non-engineers.'
                ),
                'category': 'ml',
                'tools_used': 'Google Teachable Machine, TensorFlow.js, Webcam Training, Image Classification, Transfer Learning',
                'key_features': (
                    'Three-class image classifier trained to recognize keys, wallet, and AirPods case\n'
                    'Webcam-based data collection with multiple training samples per class\n'
                    'Real-time inference showing confidence percentages for each class\n'
                    'Builder/Breaker adversarial testing to stress-test model robustness\n'
                    'Exploration of failure modes: reflections, size variations, and occlusion'
                ),
                'role_contribution': (
                    'Collected training data for all three classes using my webcam, varying angles, lighting, '
                    'and backgrounds to improve generalization. Trained the model in Teachable Machine and '
                    'tested it in real time. Then participated in the Builder/Breaker exercise where a partner '
                    'tried to fool my model with adversarial inputs — reflective surfaces on keys, partially '
                    'hidden wallets, and AirPods cases held at unusual angles.'
                ),
                'challenges': (
                    'The biggest challenge was the adversarial Breaker attacks. The model struggled with '
                    'reflective objects like keys catching light at different angles, which made them look '
                    'completely different to the model. Size differences were another issue — the AirPods case '
                    'held close to the camera vs. far away confused the classifier. I had to retrain with more '
                    'diverse samples to improve robustness.'
                ),
                'lessons_learned': (
                    'I learned that ML models are only as good as their training data — the more variation in '
                    'angles, lighting, and backgrounds during training, the more robust the model becomes. The '
                    'Builder/Breaker exercise demonstrated how easy it is to fool an image classifier with simple '
                    'tricks like occlusion or lighting changes. It reinforced why adversarial testing is critical '
                    'before deploying any ML model in production.'
                ),
                'github_link': 'https://github.com/BraeJo/FinalProject5V98',
                'demo_link': 'https://teachablemachine.withgoogle.com/',
                'order': 5,
            },
            {
                'title': 'Campus SkillSwap',
                'slug': 'campus-skillswap',
                'summary': 'A full-stack Django web application where university students can list, discover, and exchange skills and services.',
                'business_problem': (
                    'University students have diverse skills — tutoring, graphic design, music lessons, '
                    'coding help — but lack a centralized platform to connect with peers who need those skills. '
                    'Existing marketplaces are not tailored to the campus environment and don\'t account for '
                    'the unique dynamics of student-to-student exchanges.'
                ),
                'category': 'django',
                'tools_used': 'Python, Django, SQLite, Bootstrap 5, HTML/CSS, JavaScript',
                'key_features': (
                    'User registration and authentication with Django\'s built-in auth system\n'
                    'CRUD operations for skill listings (create, read, update, delete)\n'
                    'Search and filter functionality by category, price, and availability\n'
                    'User profiles with skill portfolios and review system\n'
                    'Responsive Bootstrap design with clean, professional styling'
                ),
                'role_contribution': (
                    'Sole developer of the full-stack application — designed the database schema with Django models, '
                    'built views for all CRUD operations, created responsive templates with Bootstrap, implemented '
                    'user authentication and authorization, and added search/filter functionality. Also handled '
                    'deployment configuration and testing.'
                ),
                'challenges': (
                    'The most challenging aspect was implementing the review and rating system while maintaining '
                    'data integrity — ensuring users could only review skills they had actually exchanged, preventing '
                    'duplicate reviews, and calculating aggregate ratings efficiently. Django\'s ORM made the queries '
                    'manageable but required careful model design.'
                ),
                'lessons_learned': (
                    'I gained a deep understanding of the Django framework — models, views, templates, and the ORM. '
                    'I learned how to structure a full-stack web application from scratch, handle user authentication '
                    'securely, and build an intuitive UI with Bootstrap. The project reinforced the importance of '
                    'planning your data model before writing any view or template code.'
                ),
                'github_link': 'https://github.com/BraeJo/FinalProject5V98',
                'demo_link': '',
                'order': 6,
            },
        ]

        for p_data in projects_data:
            Project.objects.update_or_create(
                slug=p_data['slug'],
                defaults=p_data,
            )
        self.stdout.write(self.style.SUCCESS(f'Loaded {len(projects_data)} projects'))

        # ── SKILLS ──
        skills_data = [
            # Languages
            {'name': 'Python', 'category': 'Languages', 'level': 'advanced', 'icon_class': 'bi bi-filetype-py', 'order': 1},
            {'name': 'JavaScript', 'category': 'Languages', 'level': 'intermediate', 'icon_class': 'bi bi-filetype-js', 'order': 2},
            {'name': 'HTML / CSS', 'category': 'Languages', 'level': 'advanced', 'icon_class': 'bi bi-filetype-html', 'order': 3},
            {'name': 'SQL', 'category': 'Languages', 'level': 'intermediate', 'icon_class': 'bi bi-database', 'order': 4},
            # Frameworks
            {'name': 'Django', 'category': 'Frameworks & Libraries', 'level': 'intermediate', 'icon_class': 'bi bi-box', 'order': 1},
            {'name': 'LangChain', 'category': 'Frameworks & Libraries', 'level': 'intermediate', 'icon_class': 'bi bi-link-45deg', 'order': 2},
            {'name': 'scikit-learn', 'category': 'Frameworks & Libraries', 'level': 'intermediate', 'icon_class': 'bi bi-graph-up', 'order': 3},
            {'name': 'Bootstrap', 'category': 'Frameworks & Libraries', 'level': 'advanced', 'icon_class': 'bi bi-bootstrap', 'order': 4},
            {'name': 'Streamlit', 'category': 'Frameworks & Libraries', 'level': 'intermediate', 'icon_class': 'bi bi-app', 'order': 5},
            # AI / ML
            {'name': 'OpenAI API', 'category': 'AI & Machine Learning', 'level': 'advanced', 'icon_class': 'bi bi-robot', 'order': 1},
            {'name': 'Google Gemini', 'category': 'AI & Machine Learning', 'level': 'intermediate', 'icon_class': 'bi bi-stars', 'order': 2},
            {'name': 'RAG Systems', 'category': 'AI & Machine Learning', 'level': 'intermediate', 'icon_class': 'bi bi-search', 'order': 3},
            {'name': 'Prompt Engineering', 'category': 'AI & Machine Learning', 'level': 'advanced', 'icon_class': 'bi bi-chat-left-text', 'order': 4},
            {'name': 'ChromaDB', 'category': 'AI & Machine Learning', 'level': 'intermediate', 'icon_class': 'bi bi-archive', 'order': 5},
            # Tools
            {'name': 'n8n', 'category': 'Tools & Platforms', 'level': 'intermediate', 'icon_class': 'bi bi-diagram-3', 'order': 1},
            {'name': 'Google AI Studio', 'category': 'Tools & Platforms', 'level': 'intermediate', 'icon_class': 'bi bi-play-circle', 'order': 2},
            {'name': 'Git / GitHub', 'category': 'Tools & Platforms', 'level': 'intermediate', 'icon_class': 'bi bi-git', 'order': 3},
            {'name': 'Docker', 'category': 'Tools & Platforms', 'level': 'beginner', 'icon_class': 'bi bi-box-seam', 'order': 4},
            {'name': 'Azure', 'category': 'Tools & Platforms', 'level': 'beginner', 'icon_class': 'bi bi-cloud', 'order': 5},
            {'name': 'Jupyter Notebook', 'category': 'Tools & Platforms', 'level': 'advanced', 'icon_class': 'bi bi-journal-code', 'order': 6},
        ]

        Skill.objects.all().delete()
        for s_data in skills_data:
            Skill.objects.create(**s_data)
        self.stdout.write(self.style.SUCCESS(f'Loaded {len(skills_data)} skills'))

        # ── EXPERIENCE ──
        experience_data = [
            {
                'title': 'Financial Administrator',
                'organization': 'Baylor University',
                'start_date': 'June 2024',
                'end_date': 'Present',
                'description': (
                    'Ensure compliance with federal and state guidelines. Served as subject matter expert '
                    'on financial systems and University business policies. Process requisitions and expense '
                    'reports, ensuring accuracy of accounting strings for correct general ledger allocation.'
                ),
                'order': 1,
            },
            {
                'title': 'Founder & President — Men\'s Club Basketball',
                'organization': 'Baylor University',
                'start_date': 'Fall 2022',
                'end_date': 'May 2024',
                'description': (
                    'Founded the men\'s club basketball team for the first time in Baylor history. '
                    'Fundraised over $4,000 in 2 months to travel to Baltimore for the national tournament. '
                    'Planned and managed the annual budget for all team activities and events.'
                ),
                'order': 2,
            },
            {
                'title': 'Assistant Manager',
                'organization': 'Tropical Smoothie Cafe',
                'start_date': 'Summer 2022',
                'end_date': 'Summer 2022',
                'description': (
                    'Managed a team of 13 employees to efficiently run a restaurant and increase owner profits. '
                    'Coordinated opening and closing operations including register counts, produce orders, '
                    'equipment checks, and security.'
                ),
                'order': 3,
            },
        ]

        Experience.objects.all().delete()
        for e_data in experience_data:
            Experience.objects.create(**e_data)
        self.stdout.write(self.style.SUCCESS(f'Loaded {len(experience_data)} experience entries'))

        self.stdout.write(self.style.SUCCESS('All data loaded successfully!'))
