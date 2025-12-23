from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def topic01_overview(request):
    return render(request, 'modules/topic01/module_overview.html')

def topic01_voltage(request):
    return render(request, 'modules/topic01/voltage_current_resistance.html')

def topic01_resistor(request):
    return render(request, 'modules/topic01/resistor_color_bands.html')

def topic01_tolerance(request):
    return render(request, 'modules/topic01/fourthBand.html')

def topic01_components(request):
    return render(request, 'modules/topic01/electronic_components.html')

def topic01_diagrams(request):
    return render(request, 'modules/topic01/circuit_diagrams.html')

def topic02_overview(request):
    return render(request, 'modules/topic02/module02_overview.html')

def topic02_buttons(request):
    return render(request, 'modules/topic02/digital_buttons.html')

def topic02_sensors(request):
    return render(request, 'modules/topic02/analog_sensors.html')

def topic02_pwm(request):
    return render(request, 'modules/topic02/pwm_output.html')

def topic02_smart_lamp(request):
    return render(request, 'modules/topic02/smart_lamp.html')

def topic03_overview(request):
    return render(request, 'modules/topic03/module03_overview.html')

def topic03_servo(request):
    return render(request, 'modules/topic03/servo_motors.html')

def topic03_dc(request):
    return render(request, 'modules/topic03/dc_motors.html')

def topic03_ultrasonic(request):
    return render(request, 'modules/topic03/ultrasonic_sensor.html')

def topic03_project(request):
    return render(request, 'modules/topic03/distance_project.html')
