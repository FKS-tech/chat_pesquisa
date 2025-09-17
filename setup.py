from setuptools import find_packages, setup

package_name = 'chat_pesquisa'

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
    maintainer='f-k-s',
    maintainer_email='f-k-s@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        	'chat_pub = chat_pesquisa.chat_publisher:main',
        	'chat_history = chat_pesquisa.chat_logger:main',
        ],
    },
)
