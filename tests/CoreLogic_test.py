from CoreLogic import SimulatedLocation, Roads, Cameras
#

def test_SimulatedLocation():
    assert SimulatedLocation().simulateLocation() != None
    assert SimulatedLocation().simulateLocation() != []

def test_RoadsReturnsSpeedLimits():
    target = (48.2105, 16.3721)
    roads = Roads(target, 50)
    assert roads.speed_limits() != None
    assert roads.speed_limits() != []

def test_ReturnsCameras():
    target = (48.2105, 16.3721)
    cameras = Cameras(target)
    assert cameras.cameras() != None
    assert cameras.cameras() != []
