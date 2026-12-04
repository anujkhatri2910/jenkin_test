pipeline {
    agent any

    stages {
        stage('checkout') {
            steps {
                git url: 'https://github.com/anujkhatri2910/jenkin_test.git', branch: 'main'
                sh "ls -ltr"
            }
        }

        stage('setup') {
            steps {
                sh "pip install -r requirements.txt"
            }
        }

        stage('test') {
            steps {
                sh "pytest"
                echo "This is Flask-Pipeline test"
            }
        }
    }
}