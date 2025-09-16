import math
#Function 1 (30): Convert the given polar coordinates (r,0) to Cartesian coordinates (x,y).
# This function should take the polar coordinates (r,0) and return Cartesian cooordinates (x,y).
def polar_to_cartisan(r,theta):
    
    x=r*math.cos(math.radians(theta))
    y=r*math.sin(math.radians(theta))
    return(round (x,5),round(y,5))

r=float(input('Enter your value for the radius:'))   #inputs given by the user
theta=float(input('What is the angle in degrees?'))

print(f"The coordinates are {polar_to_cartisan(r,theta)} in the cartisan plane ")  


    

#Function 2(30): Convert Cartesian coordinates (x,y) to polar coordinates (r,0). 
# This function shoud take the Cartesian coordinates (x,y) as input and return the polar coordinates (r,0).
def cartesian_to_polar (x,y):

    r=math.sqrt(x**2+y**2)
    theta=math.atan(math.degrees(y/x))
    return(round(r,5),round(theta,5))

x=float(input('Enter your value for x:'))    #inputs given by the user
y=float(input('Enter your value for y:'))

print(f'The coordinates are {cartesian_to_polar(x,y)} in the polar plane')



#Function 3 (40): Calculate the position of pendulum for (A,f, Φ,t).
# This function should take (A,f, Φ,t) as input and return the position value x.
def pendulum_position (A,f,Φ,t):
    
    w=2*math.pi*f
    Φ=math.radians(Φ)
    x=A*math.cos(w*t+Φ)
    return (x)

A=float(input('Enter your value for the amplitude:'))
f=float(input('Enter your value for the frequency:'))
Φ=float(input('Enter your value for Φ: '))
t=float(input('Enter your value for the time:'))
print(f'The value for the displacement is {pendulum_position(A,f,Φ,t)}:')
