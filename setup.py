try:
    from setuptools import setup
except ImportError:
    from distutils.core import setup

setup(
    name='volumentations_3D',
    version='1.0.4',
    author='Roman Sol (ZFTurbo), ashawkey, qubvel, muellerdo',
    packages=['volumentations', 'volumentations/augmentations', 'volumentations/core'],
    url='https://github.com/ZFTurbo/volumentations',
    description='Library for 3D augmentations',
    long_description='Library for 3D augmentations. Inspired by albumentations.'
                     'More details: https://github.com/ZFTurbo/volumentations',
    install_requires=[
        'scikit-image>=0.20.0,<0.23.0; python_version < "3.10"',
        'scikit-image>=0.23.2; python_version >= "3.10"',
        'scipy',
        'numpy>=1.23,<2; python_version < "3.10"',
        'numpy>=1.23,<3; python_version >= "3.10"',
    ],
    extras_require={
        'opencv': ['opencv-python>=4.7.0.72'],
        'opencv-headless': ['opencv-python-headless>=4.7.0.72'],
    },
)
