from setuptools import setup, find_packages
HYPHEN_E_DOT = "-e ."

def get_requirements(file_path:str)->list:
    '''
    This function will return the list of requirements
    '''
    with open(file_path) as file_obj:
        requirements = []
        requirements = file_obj.readlines()
        requirements = [req.replace("\n","") for req in requirements]
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
        return requirements


setup(
    name="End to End ML Project",
    version="0.0.1",
    author="Jawad Ahmad",
    author_email="jk0792571@gmail.com",
    packages=find_packages(),
    install_requires= get_requirements('requirements.txt')

)
