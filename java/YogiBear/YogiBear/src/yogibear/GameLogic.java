/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package yogibear;

//import java.awt.Image;

import java.awt.Image;
import java.io.IOException;
import javax.swing.ImageIcon;


/**
 *
 * @author krist
 */
public class GameLogic {
    private int levelNum = 1;
    private final int BEAR_WIDTH = 30;
    private final int BEAR_HEIGHT = 30;
    private boolean dead = false;
    private boolean win = false;
    private int score = 0;
    private Level level;
    
    private Bear bear;
    private long startTime;
    private long pauseTime=0;
    private boolean pause=false;
    
    public GameLogic(){
        Image bearImage = new ImageIcon("data/images/bearr.png").getImage();
        bear = new Bear(0, 0, BEAR_WIDTH, BEAR_HEIGHT, bearImage);
        loadLevel();
        resetTimer();
        
    }
    /**
     * Loads the current level 
     * If file is missing prints an error
     */
    public void loadLevel() {
        try {
            level = new Level("data/levels/level_" + levelNum + ".txt");
        } catch (IOException ex) {
            System.out.println("Level doent exist");
        }
        
        bear.setX(level.getStartX());
        bear.setY(level.getStartY());
        reset();
    }
    /**
     * Resets game state without changing lives or level
     */
    public void reset(){
        score=0;
        dead=false;
        win = false;
        
        bear.setNumOfBaskets(0);
    }
    /**
     * Performs one cycle update of game
     */
    public void update(){
        
        bear.setPrevXY();
        bear.moveX();     
        bear.moveY();
        level.collides(bear);
        level.updateRangers();
        if (level.collidesBaskets(bear)){increaseScore();}
        
        if (level.collisionWithRanger(bear)) {
            decreaseScore();
            bear.reduceNumOfLives();
            if(bear.getNumOfLives()<=0){
                dead=true;
            }else{
                       
                bear.setX(level.getStartX());
                bear.setY(level.getStartY());
            }
                    
        }
        if (bear.getNumOfBaskets()== level.getBasketsNum()){
            win = true;
        }
    }
    public int getScore(){
        return score;
    }
    public void increaseScore(){
        score +=10;
    }
    public void decreaseScore(){
        score -=5;
    }
    public boolean checkWin(){
        return win;
    }
    public boolean checkDeath(){
        return dead;

    }
    /**
     * Resets timer
     */
    public void resetTimer(){
        startTime = System.currentTimeMillis();
        pauseTime=0;
        pause = false;
        
    }
    /**
     * Pause timer
     */
    public void pauseTimer(){
        if(!pause){
            pauseTime = System.currentTimeMillis()-startTime;
            pause = true;
        }
    }
    /**
     * Resume timer
     */
    public void resumeTimer(){
        if(pause){
            startTime = System.currentTimeMillis()-pauseTime;
            pause = false;
        }
    }
    /**
     * 
     * @return formatted time in MM:SS:MS
     */
    public String elapsedTime() {
        long t=0;
        if(pause){
            t=pauseTime;
        }else{
            t=System.currentTimeMillis() - startTime;
        }
        long mins = (t/1000)/60;
        long sec = (t/1000)%60;
        long mils = (t%1000);
        return String.format("%02d:%02d:%02d",mins,sec,mils);
    }
    public Bear getBear(){return bear;}
    public Level getLevel(){return level;}
    /**
     * loads next level
     * @return false if more than 10 levels
     */
    public boolean NextLevel(){
        levelNum++;
        if (levelNum>10){
            return false;
        }else{
            loadLevel();
            return true;
        }
        
    }
    /**
     * Restart game changing everything to default
     */
    public void restart(){
        levelNum = 1;
        bear.setNumOfLives(3);
        reset();
        loadLevel();
        resetTimer();
    }
}
