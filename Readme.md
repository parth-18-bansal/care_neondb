# Directly connecting the application to the NeonDB
1) Here I first created the Sample flask applicaton with Neon Db: {sample_app.py}
2) Then I deployed and run it as a docker container. {Dockerfile}
3) I take the create the free tier account of the Neondb.
4) I provided the neon db's development branch connection string as a env to the container

# Connectiong Through Neon Local
1) I first created teh Sample flask Applicaton with Neon DB: {Sample_app.py}
2) then I wrote the docker-compose.yml file, In this I define the two services: Application and NeonDb

End: Flask applicaton running as a docker container and able to connect with the neon db server hosted in the cloud.

