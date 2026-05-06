<?php
    session_start();
    include_once('Storage.php');
    if (!isset($_SESSION['user_id'])){
        header('location: index.php');
        exit();
    }

    $userId = $_SESSION['user_id'];
    $projId = $_POST['project_id'];

    $votes = new Storage(new JsonIo('json/votes.json'));

    $voted = $votes ->findOne(['project'=>$projId, 'user'=>$userId]);
    if ($voted==null){
        $votes -> add([
            'user' => $userId,
            'project' => $projId
        ]);
    }

    header('location: index.php');
    exit();
?>