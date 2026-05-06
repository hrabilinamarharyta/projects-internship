<?php
    session_start();
    include_once('Storage.php');
    if (!isset($_SESSION['user_id'])){
        header('location: index.php');
        exit();
    }
    date_default_timezone_set("Europe/Budapest");
    $usersStr = new Storage(new JsonIo('json/users.json'));
    $userId = $_SESSION['user_id'];
    $cUser = $usersStr ->findById($_SESSION['user_id']);

    $projId = $_POST['project_id'];

    $projects = new Storage(new JsonIo('json/projects.json'));

    $project = $projects ->findById($projId);
    if ($project['status']==0){
        $project['status']=2;
        $project["approved"]=date("Y-m-d H:i:s");
        $projects->update($projId,$project);
    }

    header('location: project.php?id=' . $project['id']);
    exit();
?>