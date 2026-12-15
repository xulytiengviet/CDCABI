from setuptools import setup, Extension
setup(name="cdcabi",version="0.3.0rc3",description="CDCABI candidate native reference SDK",python_requires=">=3.10",
    package_dir={"":"packages/python"},packages=["cdcabi"],package_data={"cdcabi":["oracle.cjs"]},
    ext_modules=[Extension("cdcabi._native",["packages/python/native.c","src/cdcabi.c"],include_dirs=["include"])],
    entry_points={"console_scripts":["cdc=cdcabi.cli:main"]})
