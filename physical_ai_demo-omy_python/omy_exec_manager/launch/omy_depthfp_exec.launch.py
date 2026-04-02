from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            "command",
            default_value="빨간 블록을 집어서 오른쪽에 5cm 옮겨서 내려놔",
            description="Korean pick command"
        ),

        Node(
            package="omy_skill_server",
            executable="omy_skill_server",
            name="omy_skill_server",
            output="screen",
            parameters=[{
                "arm_group": "arm",
                "gripper_group": "gripper",
                "planning_pipeline": "ompl",
                "planner_id": "",
                "planning_frame": "link0",
                "ik_timeout_s": 0.5
            }],
        ),
        Node(
            package="omy_exec_manager",
            executable="omy_depthfp_exec",
            name="omy_depthfp_exec",
            output="screen",
            parameters=[
                {"base_frame": "link0"},
                {"detected_bboxes_topic": "/detected_bboxes"},
                {"foundationpose_pose_topic": "/foundationpose/pose"},
                {"depth_image_topic": "/camera/camera/depth/image_rect_raw"},
                {"depth_info_topic": "/camera/camera/depth/camera_info"},
                {"camera_image_topic": "/camera/color/image_raw"},
                {"startup_command": LaunchConfiguration("command")},
            ],
        ),
    ])

