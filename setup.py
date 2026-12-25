from setuptools import find_packages, setup

package_name = 'debrisclean'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='yoda',
    maintainer_email='yoda@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
           'camera = debrisclean.camera_node:main',
           'detector = debrisclean.detector_node:main',
           'distance = debrisclean.distance_node:main',
           'llm = debrisclean.llm_node:main',
        ],
    },
)
