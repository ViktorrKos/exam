pipeline {
    agent any
    environment {
        IMAGE_NAME = 'vkdevinfo/exam-days'
        PATH = "C:\\Users\\Viktor\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin;${env.PATH}"
    }
    stages {
        stage('Build') {
            steps {
                bat 'docker build -t %IMAGE_NAME%:%BUILD_NUMBER% -t %IMAGE_NAME%:latest .'
            }
        }
        stage('Test') {
            steps {
                bat 'docker run --rm %IMAGE_NAME%:latest python -m pytest -v'
            }
        }
        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                                 usernameVariable: 'DH_USER', passwordVariable: 'DH_PASS')]) {
                    bat 'echo %DH_PASS%| docker login -u %DH_USER% --password-stdin'
                    bat 'docker push %IMAGE_NAME%:%BUILD_NUMBER%'
                    bat 'docker push %IMAGE_NAME%:latest'
                }
            }
        }
        stage('Deploy') {
            steps {
                bat 'docker rm -f exam-days || echo no old container'
                bat 'docker run -d --name exam-days -p 5000:5000 %IMAGE_NAME%:latest'
            }
        }
    }
}