pipeline {
    agent any

    stages {
        step{
            git url:'https://github.com/anujkhatri2910/jenkin_test.git', branch:'main'
            sh "ls -ltr"
        }

    stage('setup'){
        setps {
            sh "pip install -r requirements.txt"
        }
    }    
    satge('test') {
        step {
            sh "pytest"
        }
    }
        
}