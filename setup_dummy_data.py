import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecoplay.settings')
django.setup()

from core.models import User
from education.models import Lesson, Quiz
from gamification.models import Challenge, Badge

def run():
    print("Creating superuser/admin...")
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@ecoplay.com', 'adminpass')
    
    print("Creating teachers and students...")
    t1, _ = User.objects.get_or_create(username='teacher_sarah', defaults={'role': 'teacher', 'school_name': 'Green Valley High'})
    t1.set_password('pass123')
    t1.save()
    
    s1, _ = User.objects.get_or_create(username='student_alex', defaults={'role': 'student', 'school_name': 'Green Valley High', 'eco_points': 150})
    s1.set_password('pass123')
    s1.save()

    s2, _ = User.objects.get_or_create(username='student_maya', defaults={'role': 'student', 'school_name': 'Green Valley High', 'eco_points': 220})
    s2.set_password('pass123')
    s2.save()
    
    print("Creating badges...")
    Badge.objects.get_or_create(name='Waste Warrior', points_required=100, description="Completed first waste challenge")
    Badge.objects.get_or_create(name='Green Thumb', points_required=200, description="Planted a tree")
    
    print("Creating lessons and quizzes...")
    lessons_data = [
        ("The Power of Composting", "Composting is the natural process of recycling organic matter...", 50, "What should NOT go in a compost bin?", "Vegetable peels", "Dry leaves", "Plastic bags", "Coffee grounds", 3),
        ("Understanding Carbon Footprint", "A carbon footprint is the total amount of greenhouse gases...", 75, "Which of the following helps reduce your carbon footprint?", "Leaving lights on", "Taking public transport", "Driving alone", "Using a private jet", 2),
        ("Water Conservation Basics", "Water conservation is the practice of using water efficiently...", 40, "What is a good way to save water at home?", "Taking long baths", "Fixing leaky faucets", "Washing driveway", "Leaving tap running", 2),
        ("Ocean Pollution", "Oceans are filling with plastic waste endangering marine life...", 60, "Which of these takes the longest to decompose in the ocean?", "Apple core", "Paper towel", "Plastic bottle", "Cotton shirt", 3),
        ("Renewable Energy Sources", "Renewable energy comes from natural sources that are constantly replenished...", 80, "Which energy source is NOT renewable?", "Solar", "Wind", "Coal", "Geothermal", 3),
        ("The Importance of Bees", "Bees are crucial pollinators for our food supply...", 70, "Why are bees important?", "They produce honey", "They sting", "They pollinate crops", "They fly fast", 3),
        ("Fast Fashion Impact", "Fast fashion leads to immense clothing waste and pollution...", 50, "What's the best alternative to fast fashion?", "Buying more cheap clothes", "Throwing clothes away", "Thrifting and mending", "Washing clothes daily", 3),
        ("E-Waste Crisis", "Electronic waste contains toxic chemicals if not recycled properly...", 90, "Where should you dispose of old batteries?", "Regular trash", "Compost", "E-waste dropoff", "The ocean", 3),
        ("Deforestation Consequences", "Cutting down forests leads to loss of biodiversity and climate change...", 100, "What gas do trees absorb from the atmosphere?", "Oxygen", "Carbon Dioxide", "Nitrogen", "Helium", 2),
        ("Sustainable Agriculture", "Farming methods that protect the environment and public health...", 65, "What is a sustainable farming practice?", "Heavy pesticide use", "Crop rotation", "Monocropping", "Deforestation", 2),
        ("Green Building Design", "Building homes with sustainable materials and energy efficiency...", 55, "Which feature makes a home 'green'?", "Single-pane windows", "Solar panels", "Incandescent bulbs", "Poor insulation", 2),
        ("The Circular Economy", "An economic system aimed at eliminating waste and the continual use of resources...", 80, "The circular economy focuses on:", "Take-make-dispose", "Reduce-reuse-recycle", "Producing more plastic", "Increasing landfill use", 2),
        ("Air Quality & Health", "Poor air quality can lead to severe health issues...", 45, "Which contributes most to urban air pollution?", "Bicycles", "Electric cars", "Gasoline vehicles", "Walking", 3)
    ]
    for ld in lessons_data:
        lesson, _ = Lesson.objects.get_or_create(title=ld[0], defaults={'content': ld[1], 'points_awarded': ld[2]})
        Quiz.objects.get_or_create(lesson=lesson, defaults={'question': ld[3], 'option_1': ld[4], 'option_2': ld[5], 'option_3': ld[6], 'option_4': ld[7], 'correct_option': ld[8]})

    print("Creating challenges...")
    Challenge.objects.get_or_create(title="Plant a Sapling", description="Take a photo of yourself planting a small tree in a designated safe area.", points_reward=200)
    Challenge.objects.get_or_create(title="Plastic-Free Week", description="Write a short summary on how you avoided single-use plastics for a week.", points_reward=100)
    Challenge.objects.get_or_create(title="Community Cleanup", description="Gather 3 pieces of litter from your local park and properly dispose of them.", points_reward=150)
    Challenge.objects.get_or_create(title="Meatless Monday", description="Upload a picture of a 100% vegetarian meal you prepared to reduce emissions.", points_reward=50)
    
    print("Done!")

if __name__ == '__main__':
    run()
