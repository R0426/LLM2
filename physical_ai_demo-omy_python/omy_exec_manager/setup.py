import os
from glob import glob
from setuptools import setup, find_packages


package_name = 'omy_exec_manager'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/omy_llm_exec.launch.py']),
        ('share/' + package_name + '/launch', ['launch/omy_simple_exec.launch.py'],),
        ('share/' + package_name + '/launch', ['launch/omy_depthfp_exec.launch.py'],),
        ('share/' + package_name + '/launch', ['launch/omy_dual.launch.py'],),
        ('share/' + package_name + '/config', ['config/params.yaml'],),
        ('share/' + package_name + '/config', ['config/dual_params.yaml'],),
        (os.path.join('share', package_name, 'web_ui'), glob('web_ui/*')),
    ],
    install_requires=['setuptools', 'requests'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@todo.todo',
    description='Exec manager: LLM plan -> ROS2 actions',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'omy_exec_manager = omy_exec_manager.exec_manager:main',
            'position_exec = omy_exec_manager.00_position:main',
            'omy_simple_exec = omy_exec_manager.01_simple_pick_place:main',
            'llm_omy_exec = omy_exec_manager.02_llm_pick_place:main',
            'omy_depthfp_exec = omy_exec_manager.03_depthfp_pick_place:main',
            'dual_omy_exec = omy_exec_manager.04_dual_pick_place:main',
        
        ],
    },
)
