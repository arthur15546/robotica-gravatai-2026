from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port, Button
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.iodevices import XboxController

hub = PrimeHub()

roda_d = Motor(Port.B)
roda_e = Motor(Port.F, Direction.COUNTERCLOCKWISE)

base = DriveBase(roda_e, roda_d, wheel_diameter=87.20, axle_track=151.29)
base.use_gyro(True)

base.settings(straight_speed=1000)
base.arc(500, 720)
hub.speaker.beep()