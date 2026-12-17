#!/bin/bash
# usage: dl.sh URL name
curl -s -o /home/user/kun-learner-profile/work/raw/$2 "$1" && echo done $2
