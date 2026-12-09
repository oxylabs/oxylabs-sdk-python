from setuptools import find_packages, setup


def get_version(rel_path):
    with open(rel_path, "r") as file:
        for line in file.read().splitlines():
            if line.startswith("__version__"):
                delim = '"' if '"' in line else "'"
                return line.split(delim)[1]
        else:
            raise RuntimeError("Unable to find version string.")


def get_long_description(rel_path):
    with open(rel_path, "r", encoding="utf-8") as file:
        return file.read()


setup(
    name="oxylabs",
    version=get_version("src/oxylabs/_version.py"),
    description="Official Python library for Oxylabs Scraper APIs",
    long_description=get_long_description("README.md"),
    long_description_content_type="text/markdown",
    url="https://oxylabs.io/",
    author="Oxylabs",
    author_email="support@oxylabs.io",
    license="MIT",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=["aiohttp", "requests"],
)
