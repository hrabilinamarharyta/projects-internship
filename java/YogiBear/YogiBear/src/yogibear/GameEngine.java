/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package yogibear;

import java.awt.Dimension;
import java.awt.Graphics;
import java.awt.Image;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.AbstractAction;
import javax.swing.ImageIcon;
import javax.swing.JButton;
import javax.swing.JPanel;
import javax.swing.KeyStroke;
import javax.swing.Timer;
import javax.swing.JLabel;
import java.awt.BorderLayout;
import java.sql.SQLException;
import javax.swing.JTextField;

/**
 *
 * @author krist
 */
public class GameEngine extends JPanel{
    private final int FPS = 240;
    

    private final int BEAR_MOVEMENT = 4;
    private GameLogic gameLogic;
    private boolean paused = false;
    private Image background;
    private Level level;
    private Bear bear;
    private Timer newFrameTimer;
    private Timer timer;
    private JLabel timeLabel;
    private long startTime;
    private JLabel lives;
    private JLabel baskets;
    private JPanel gameOverPanel;
    
    private HighScores highScores;

    public GameEngine(HighScores highScores) {
        super();
        this.highScores = highScores;
        background = new ImageIcon("data/images/bg.png").getImage();
        gameLogic = new GameLogic();
        bear = gameLogic.getBear();
        level = gameLogic.getLevel();
        
        setKeys();
        
        JPanel infoPanel = new JPanel(new BorderLayout());
        timeLabel = new JLabel(" ");
        timeLabel.setHorizontalAlignment(JLabel.RIGHT);
        timer = new Timer(10, new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                timeLabel.setText(gameLogic.elapsedTime());
            }
        });
        timer.start();
        infoPanel.add(timeLabel,BorderLayout.SOUTH);
        this.add(infoPanel);
//        gameLogic.restart();
        
        lives = new JLabel("Lives: 3/3");
        baskets = new JLabel("Baskets: 0/0");
        infoPanel.add(lives,BorderLayout.NORTH);
        infoPanel.add(baskets,BorderLayout.CENTER);
        
        newFrameTimer = new Timer(1000 / FPS, new NewFrameListener());
        newFrameTimer.start();
        
        
        
    }
    /**
     * Maps keyboard keys to movement actions using Swing InputMap/ActionMap
     * A/D = horizontal, W/S = vertical movement
     */
    private void setKeys(){
        //LEFT
        this.getInputMap().put(KeyStroke.getKeyStroke("pressed A"), "pressed left");
        this.getActionMap().put("pressed left", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
                bear.setVelx(-BEAR_MOVEMENT);
            }
        });
        this.getInputMap().put(KeyStroke.getKeyStroke("released A"), "released left");
        this.getActionMap().put("released left", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
                bear.setVelx(0);
            }
        });
        
        //RIGHT
        this.getInputMap().put(KeyStroke.getKeyStroke("pressed D"), "pressed right");
        this.getActionMap().put("pressed right", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
                bear.setVelx(BEAR_MOVEMENT);

            }
        });
        this.getInputMap().put(KeyStroke.getKeyStroke("released D"), "released right");
        this.getActionMap().put("released right", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
//                bear.setVelx(BEAR_MOVEMENT);
                bear.setVelx(0);
            }
        });
        
        //UP
        this.getInputMap().put(KeyStroke.getKeyStroke("pressed W"), "pressed up");
        this.getActionMap().put("pressed up", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
//                bear.jump();
                bear.setVely(-BEAR_MOVEMENT);

            }
        });
        this.getInputMap().put(KeyStroke.getKeyStroke("released W"), "released up");
        this.getActionMap().put("released up", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
//                bear.setVelx(BEAR_MOVEMENT);
                bear.setVely(0);
            }
        });
        
        //DOWN
        this.getInputMap().put(KeyStroke.getKeyStroke("pressed S"), "pressed down");
        this.getActionMap().put("pressed down", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
                bear.setVely(BEAR_MOVEMENT);

            }
        });
        this.getInputMap().put(KeyStroke.getKeyStroke("released S"), "released down");
        this.getActionMap().put("released down", new AbstractAction() {
            @Override
            public void actionPerformed(ActionEvent ae) {
                bear.setVely(0);
            }
        });
    }
    /**
     * Toggles pause state of the game (used for leaderboard overlay or game over)
     */
    public void inversePaused(){
        this.paused = !paused;
    }
    
    public void updateUI(){
        
        if(bear!=null){
            bear = gameLogic.getBear();
            level = gameLogic.getLevel();
            lives.setText("Lives: "+bear.getNumOfLives()+"/3 ");
            baskets.setText("Collected Baskets: "+bear.getNumOfBaskets()+"/"+level.getBasketsNum());
        }
    }
    public GameLogic getGameLogic(){
        return gameLogic;
    }
    /**
     * Restarts entire gameplay back to level 1 → resets bear, score, time, items
     */
    public void restart(){
        gameLogic.restart();
    }
    /**
     * Displays the Game Over UI window where the player can enter their name
     * Also stops the timer and freezes game updates
     */
    public void gameOver(){

        paused = true;
        timer.stop();
        gameOverPanel = new JPanel();
        gameOverPanel.setBounds(440, 280, 200, 150);
        gameOverPanel.setLayout(new BorderLayout());
        JLabel label = new JLabel("Game Over! Enter your name: ");
        gameOverPanel.add(label,BorderLayout.NORTH);
        
        JTextField nameArea = new JTextField();
        nameArea.setPreferredSize(new Dimension(60,60));
        gameOverPanel.add(nameArea, BorderLayout.CENTER);
        
        JButton ok = new JButton("Ok");
        ok.addActionListener(new OkButtonListener(nameArea));
        gameOverPanel.add(ok,BorderLayout.SOUTH);
        this.setLayout(null);
        this.add(gameOverPanel);
        
        repaint();
    }
    /**
     * Stops the on-screen timer refresh
     */
    public void stopTImer(){
        timer.stop();
    }
    /**
     * Resumes the on-screen timer refresh
     */
    public void startTImer(){
        timer.start();
    }
//
    class OkButtonListener implements ActionListener {

        private final JTextField nameArea;

        public OkButtonListener(JTextField nameArea) {
                this.nameArea = nameArea;
            
        }

        @Override
        public void actionPerformed(ActionEvent ae) {
            String name = nameArea.getText();
            if (name.isEmpty()) name="Player";
            try{
                highScores.putHighScore(name, gameLogic.getScore(), gameLogic.elapsedTime());
            }catch(SQLException ex){
                
            }
            remove(gameOverPanel);
            repaint();
            paused = false;
//            levelNum=1;
            gameLogic.restart();
            gameLogic.resetTimer();
            timer.start();
            
        }
    }
    /**
     * Renders background, level grid, player sprite and rangers.
     *
     * @param grphcs graphics context
     */
    @Override
    protected void paintComponent(Graphics grphcs) {
        super.paintComponent(grphcs);
        grphcs.drawImage(background, 0, 0, 1280, 720, null);
        gameLogic.getLevel().draw(grphcs);
        gameLogic.getBear().draw(grphcs);
    }

    class NewFrameListener implements ActionListener {

        @Override
        public void actionPerformed(ActionEvent ae) {
            if (!paused) {
                
                gameLogic.update();
                
                
                if(gameLogic.checkDeath()){
                    paused = true;
                    gameOver();}
                if(gameLogic.checkWin()){
                    if (!gameLogic.NextLevel()){
                        paused = true;
                        gameOver();
                    }
                }
            }
            updateUI();
            repaint();
        }

    }
}
