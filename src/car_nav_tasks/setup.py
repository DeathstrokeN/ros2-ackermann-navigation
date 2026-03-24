from setuptools import setup
package_name = "car_nav_tasks"
setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Your Name",
    maintainer_email="developer@example.com",
    description="Mission commander for Ackermann Nav2 demo.",
    license="MIT",
    entry_points={"console_scripts": ["mission_commander = car_nav_tasks.mission_commander:main"]},
)
