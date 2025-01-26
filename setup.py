import setuptools

# Get requirements from requirements.txt, stripping the version tags
with open('requirements.txt') as f:
    requires = [
        r.split('/')[-1] if r.startswith('git+') else r
        for r in f.read().splitlines()]

with open('README.md') as file:
    readme = file.read()

setuptools.setup(name='xenonnt_plot_style',
                 version='0.0.1',
                 description='plot settings for XENONnT',
                 author='The XENON collaboration',
                 url='https://github.com/XENONnT/Paper_Plots',
                 long_description=readme,
                 long_description_content_type="text/markdown",
                 setup_requires=['pytest-runner'],
                 install_requires=requires,
                 tests_require=requires + [
                     'pytest',
                 ],
                 python_requires=">=3.6",
                 packages=setuptools.find_packages(),
                 package_data={'xenon_plot_style': ['xenon_plot_style/styles/*', 'xenon_plot_style/img/*', 'xenon_plot_style/logos/*']},
                 include_package_data=True,
                 scripts=[],
                 classifiers=[
                     'Development Status :: 4 - Beta',
                     'License :: OSI Approved :: BSD License',
                     'Natural Language :: English',
                     'Programming Language :: Python :: 3.6',
                     'Intended Audience :: Science/Research',
                     'Programming Language :: Python :: Implementation :: CPython',
                     'Topic :: Scientific/Engineering :: Physics',
                 ],
                 zip_safe=False)
