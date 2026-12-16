from plugs.manager import PlugManager
from plugs.plug import Plug

care_scribe = Plug(
    name="care_scribe",
    package_name="git+https://github.com/eka-care/care_scribe.git",
    version="@7c4ca29d12eccc016d484f957a65ad3495c0e7af",
)

abdm = Plug(
    name="abdm",
    package_name="git+https://github.com/ohcnetwork/care-abdm.git",
    version="@969a27839c02baeee319de1c07f1f93ef145b959#subdirectory=backend",
)

plugs = [care_scribe, abdm]

manager = PlugManager(plugs)
