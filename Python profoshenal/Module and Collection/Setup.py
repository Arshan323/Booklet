# python.exe -m pip install --upgrade pip
# python.exe -m pip install --upgrade setuptools
import setuptools

setuptools.setup(
    name="test1",
    classifiers="python",
    description="test1 is ...",
    version="0.0.1",
    license="MIT license",
    author="arshan",
    author_email="example@gmail.com",
    password=1234,
    python_requires=">=3.6",
    packages=setuptools.find_packages(where="src"),
    package_dir={"": "src"}

)
