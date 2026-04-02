from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # launch 파일이 있는 패키지(예: bringup 패키지) 기준으로 config/params.yaml을 찾습니다.
    exec_param = get_package_share_directory("omy_exec_manager")
    param_file = os.path.join(exec_param, "config", "dual_params.yaml")

    return LaunchDescription([
        
        Node(
            package="omy_skill_server",
            executable="omy_skill_server",
            namespace="left",
            name="omy_skill_server",
            parameters=[param_file],
        ),
        Node(
            package="omy_skill_server",
            executable="omy_skill_server",
            namespace="right",
            name="omy_skill_server",
            parameters=[param_file],
        ),
        # Node(
        #     package="omy_skill_server",
        #     executable="omy_skill_server",
        #     name="omy_skill_server",
        #     output="screen",
        #     parameters=[param_file],
        # ),
        Node(
            package="omy_exec_manager",
            executable="dual_omy_exec",
            name="omy_exec_manager",
            output="screen",
            parameters=[param_file],
        ),
    ])
