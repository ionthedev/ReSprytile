import platform
import bpy

# Defines system architechture
def detect_system():
    machine = platform.machine().lower()
    return {
        'is_apple_silicon': machine in {'arm64', 'aarch64'}
    }

system_info = detect_system()

if system_info['is_apple_silicon']:
    from . import spryTile_OS_Apple
    classes = (spryTile_OS_Apple)

else:
    print("Running on non-Apple architecture, importing Sprytile GUI path.")
    from . import spryTile_OS_EverythingElse
    classes = (spryTile_OS_EverythingElse)

classe = classes
def register():
    for c in classe.classes:
        bpy.utils.register_class(c)


def unregister():
    for c in classe.classes:
        bpy.utils.unregister_class(c)


if __name__ == '__main__':
    register()
