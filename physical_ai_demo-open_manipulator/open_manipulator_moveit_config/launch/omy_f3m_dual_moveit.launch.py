#!/usr/bin/env python3
import os
from pathlib import Path

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue

from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    declared_arguments = [
        DeclareLaunchArgument(
            'start_rviz', default_value='true', description='Whether to execute rviz2'
        ),
        DeclareLaunchArgument(
            'use_sim',
            default_value='false',
            description='Whether to use simulation time',
        ),
        DeclareLaunchArgument(
            'warehouse_sqlite_path',
            default_value=os.path.expanduser('~/.ros/warehouse_ros.sqlite'),
            description='Path where the warehouse database should be stored',
        ),
        DeclareLaunchArgument(
            'publish_robot_description_semantic',
            default_value='true',
            description='Whether to publish robot description semantic',
        ),
    ]

    start_rviz = LaunchConfiguration('start_rviz')
    use_sim = LaunchConfiguration('use_sim')
    warehouse_sqlite_path = LaunchConfiguration('warehouse_sqlite_path')
    publish_robot_description_semantic = LaunchConfiguration('publish_robot_description_semantic')

    # === B안 핵심: xacro를 여기서 직접 실행해서 URDF 문자열을 만든다 ===
    urdf_xacro = PathJoinSubstitution([
        FindPackageShare('open_manipulator_description'),
        'urdf', 'omy_f3m', 'omy_f3m_dual.urdf.xacro'
    ])

    robot_description = ParameterValue(
        Command([
            PathJoinSubstitution([FindExecutable(name='xacro')]),
            ' ',
            urdf_xacro,
            ' ',
            'use_sim:=', use_sim,
        ]),
        value_type=str
    )

    moveit_config = (
        MoveItConfigsBuilder(
            robot_name='omy_f3m_dual',
            package_name='open_manipulator_moveit_config'
        )
        .robot_description_semantic(Path('config') / 'omy_f3m_dual' / 'omy_f3m_dual.srdf')
        .joint_limits(Path('config') / 'omy_f3m_dual' / 'joint_limits.yaml')
        .trajectory_execution(Path('config') / 'omy_f3m_dual' / 'moveit_controllers.yaml')
        .robot_description_kinematics(Path('config') / 'omy_f3m_dual' / 'kinematics.yaml')
        .to_moveit_configs()
    )

    warehouse_ros_config = {
        'warehouse_plugin': 'warehouse_ros_sqlite::DatabaseConnection',
        'warehouse_host': warehouse_sqlite_path,
    }

    moveit_controllers_file = PathJoinSubstitution(
        [FindPackageShare('open_manipulator_moveit_config'),
        'config', 'omy_f3m_dual', 'moveit_controllers.yaml']
    )

    joint_states_merge_node = Node(
        package='open_manipulator_moveit_config',
        executable='joint_states_merge.py',
        name='joint_states_merge',
        output='screen',
    )

    move_group_node = Node(
        package='moveit_ros_move_group',
        executable='move_group',
        output='screen',
        parameters=[
            moveit_config.to_dict(),
            warehouse_ros_config,
            moveit_controllers_file,
            {
                'use_sim_time': use_sim,
                'publish_robot_description_semantic': publish_robot_description_semantic,
                'robot_description': robot_description,  # ★ 여기!
            },
        ],
    )

    rviz_config_file = PathJoinSubstitution(
        [FindPackageShare('open_manipulator_moveit_config'), 'config', 'moveit.rviz']
    )

    rviz_node = Node(
        package='rviz2',
        condition=IfCondition(start_rviz),
        executable='rviz2',
        name='rviz2_moveit',
        output='log',
        arguments=['-d', rviz_config_file],
        parameters=[
            moveit_config.robot_description_semantic,
            moveit_config.robot_description_kinematics,
            moveit_config.planning_pipelines,
            moveit_config.joint_limits,
            warehouse_ros_config,
            {
                'use_sim_time': use_sim,
                'robot_description': robot_description,  # ★ RViz도 동일
            },
        ],
    )

    return LaunchDescription(declared_arguments + [joint_states_merge_node, move_group_node, rviz_node])
