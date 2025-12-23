from django.urls import path
from . import views

app_name = 'modules'

urlpatterns = [
    path('', views.index, name='index'),
    path('modules/topic01/', views.topic01_overview, name='topic01_overview'),
    path('modules/topic01/voltage/', views.topic01_voltage, name='topic01_voltage'),
    path('modules/topic01/resistor/', views.topic01_resistor, name='topic01_resistor'),
    path('modules/topic01/tolerance/', views.topic01_tolerance, name='topic01_tolerance'),
    path('modules/topic01/components/', views.topic01_components, name='topic01_components'),
    path('modules/topic01/diagrams/', views.topic01_diagrams, name='topic01_diagrams'),

    # Module 2: Digital & Analog
    path('modules/topic02/', views.topic02_overview, name='topic02_overview'),
    path('modules/topic02/buttons/', views.topic02_buttons, name='topic02_buttons'),
    path('modules/topic02/sensors/', views.topic02_sensors, name='topic02_sensors'),
    path('modules/topic02/pwm/', views.topic02_pwm, name='topic02_pwm'),
    path('modules/topic02/smart_lamp/', views.topic02_smart_lamp, name='topic02_smart_lamp'),

    # Module 3: Motors & Movement
    path('modules/topic03/', views.topic03_overview, name='topic03_overview'),
    path('modules/topic03/servo/', views.topic03_servo, name='topic03_servo'),
    path('modules/topic03/dc_motors/', views.topic03_dc, name='topic03_dc'),
    path('modules/topic03/ultrasonic/', views.topic03_ultrasonic, name='topic03_ultrasonic'),
    path('modules/topic03/project/', views.topic03_project, name='topic03_project'),
]
