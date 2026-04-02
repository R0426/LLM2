from setuptools import setup

package_name = 'omy_skill_server'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@todo.todo',
    description='OMY skill server using MoveItPy',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'omy_skill_server = omy_skill_server.skill_server:main',
        ],
    },
)
