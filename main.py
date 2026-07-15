from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port, Button
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.iodevices import XboxController

hub = PrimeHub()
controle = XboxController()

roda_e = Motor(Port.B, Direction.COUNTERCLOCKWISE)
roda_d = Motor(Port.F)

base = DriveBase(roda_e, roda_d, wheel_diameter=87, axle_track=155)
base.use_gyro(True)

roda_d.run(speed= 360)