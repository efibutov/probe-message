from setuptools import setup, find_packages

setup(
    name='probe-message',
    version='0.1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[],
    author='Efi Butovski',
    description='Simple IPC class for Probe project',
    license='MIT',
    python_requires='>=3.8',
)
